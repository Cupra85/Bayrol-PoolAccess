"""Gemeinsame Grundlage aller Entitaeten."""
from __future__ import annotations

from collections.abc import Callable
import re
from typing import TYPE_CHECKING, Any

from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.entity import Entity
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN, MODELS, SIGNAL_UPDATE, TOPIC_MESSAGE_LIST
from .standard import MESSAGE_KEYS, MESSAGE_KINDS, category, default_on

if TYPE_CHECKING:
    from . import BayrolConfigEntry, BayrolData


def serial_slug(serial: str) -> str:
    """26ASE2-00000 -> 26ase2_00000"""
    return re.sub(r"[^a-z0-9]+", "_", serial.lower()).strip("_")


def unique_id(serial: str, point: dict[str, Any]) -> str:
    """Eindeutige Kennung. Standardwerte haengen nicht am Thema."""
    if point.get("standard"):
        return f"{serial}_std_{point['key']}"
    return f"{serial}_{point['id']}"


@callback
def setup_platform(
    hass: HomeAssistant,
    entry: BayrolConfigEntry,
    async_add_entities: AddEntitiesCallback,
    platform: str,
    factory: Callable[[BayrolData, dict[str, Any]], Entity],
) -> None:
    """Legt Entitaeten an, beim PoolManager 5 weitere nach der Erstabfrage."""
    data = entry.runtime_data
    standard = [p for p in data.tables["standard"] if p["platform"] == platform]
    if standard:
        async_add_entities([factory(data, point) for point in standard])
    # Ab Werk aktive Datenpunkte gibt es immer, die uebrigen nur mit der Option
    points = {
        p["id"]: p
        for p in data.tables["points"]
        if p["platform"] == platform and (data.extra or p["active"])
    }
    added: set[str] = set()

    def _wanted(point: dict[str, Any]) -> bool:
        # Automatic: immer alle, die meisten deaktiviert. PoolManager 5: was das
        # Geraet beantwortet hat.
        return data.device_key == "automatic" or point["id"] in data.discovered

    @callback
    def _add(candidates: list[dict[str, Any]]) -> None:
        new = [p for p in candidates if p["id"] not in added]
        added.update(p["id"] for p in new)
        if new:
            async_add_entities([factory(data, p) for p in new])

    @callback
    def _discovered(topic_id: str) -> None:
        if topic_id in points:
            _add([points[topic_id]])

    entry.async_on_unload(
        async_dispatcher_connect(
            hass, SIGNAL_UPDATE.format(entry.entry_id), _discovered
        )
    )
    _add([p for p in points.values() if _wanted(p)])


class BayrolEntity(Entity):
    """Bindet einen Datenpunkt an eine Entitaet."""

    _attr_has_entity_name = True
    _attr_should_poll = False
    # Lange, unveraenderliche Texte gehoeren nicht in die Datenbank
    _unrecorded_attributes = frozenset({"beschreibung", "topic", "werkswert"})
    _platform: str

    def __init__(self, data: BayrolData, point: dict[str, Any]) -> None:
        self.data = data
        self.hub = hub = data.hub
        self.point = point
        self.topic_id: str = point["id"]
        # Meldungen des Automatic stehen gesammelt in Topic 10
        self._listen_id = (
            TOPIC_MESSAGE_LIST
            if data.device_key == "automatic" and point["kind"] == "meldung"
            else point.get("source", self.topic_id)
        )
        self._attr_unique_id = unique_id(hub.serial, point)
        # Uebrige Datenpunkte aktiviert der Nutzer bei Bedarf selbst
        self._attr_entity_registry_enabled_default = (
            default_on(data.device_key, point) and self.topic_id not in data.invalid
        )
        self._attr_translation_key = point["tkey"]
        if group := category(point):
            self._attr_entity_category = EntityCategory(group)
        self.entity_id = (
            f"{self._platform}.bayrol_{serial_slug(hub.serial)}_{point['key']}"
        )
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, hub.serial)},
            manufacturer="BAYROL",
            model=MODELS[data.model],
            name=f"Bayrol {MODELS[data.model]} {hub.serial}",
            serial_number=hub.serial,
            configuration_url="https://www.bayrol-poolaccess.de/",
        )

    async def async_added_to_hass(self) -> None:
        """Auf neue Werte hoeren."""
        self.async_on_remove(
            self.hub.add_listener(self._listen_id, self.async_write_ha_state)
        )

    @property
    def available(self) -> bool:
        """Verfuegbar, sobald ein gueltiger Wert da ist.

        Der PoolManager meldet "valid":false, wenn ein Datenpunkt zur
        Ausstattung der Anlage nicht passt.
        """
        return (
            self.hub.connected
            and (payload := self._payload) is not None
            and payload.get("valid") is not False
        )

    @property
    def _payload(self) -> dict[str, Any] | None:
        return self.hub.payload(self._listen_id)

    @property
    def _raw(self) -> Any:
        return (self._payload or {}).get("v")

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Thema, Werkswert und Erklaerung des Herstellers."""
        attrs: dict[str, Any] = {"topic": self.hub.topic_value(self._listen_id)}
        if self.point.get("default") is not None and self._platform == "number":
            attrs["werkswert"] = self.point["default"]
        if text := self.data.tables["help"].get(self.topic_id):
            attrs["beschreibung"] = text
        return attrs

    def _text(self, code: Any) -> str:
        """Klartext eines Auswahlcodes, sonst der Code selbst."""
        if str(code) in (texts := self.point.get("texts", {})):
            return texts[str(code)]
        return self.data.tables["options"].get(str(code), str(code))

    def _scaled(self, raw: Any) -> float | int | None:
        try:
            value = round(float(raw) * self.point["scale"], 6)
        except (TypeError, ValueError):
            return None
        return int(value) if value.is_integer() else value

    async def _async_write(
        self,
        value: int | str | list[int],
        topic: str | None = None,
        body: dict[str, Any] | None = None,
    ) -> None:
        if not self.data.write_enabled:
            raise ServiceValidationError(
                translation_domain=DOMAIN, translation_key="write_disabled"
            )
        await self.hub.async_set(topic or self.topic_id, value, body)


def message_codes(raw: Any) -> list[str]:
    """Codes aus Topic 10: Liste, Einzelwert oder kommagetrennt."""
    if raw is None:
        return []
    items = raw if isinstance(raw, list) else str(raw).split(",")
    codes = (str(item).strip() for item in items)
    return [code for code in codes if code and code not in ("0", "8.0")]


def wire_code(code: str) -> int | str:
    """Automatic-Codes (19.x) sind Zeichenketten, PM5-Codes ganze Zahlen."""
    return int(code) if code.isdigit() else code


def message_details(data: BayrolData, raw: Any) -> list[dict[str, str]]:
    """Code, Kennung, Art und Text aller Meldungen."""
    details = []
    for code in message_codes(raw):
        key = MESSAGE_KEYS.get(code, f"unknown_{code.replace('.', '_')}")
        details.append(
            {
                "code": code,
                "key": key,
                "type": MESSAGE_KINDS.get(code, "warning") if code in MESSAGE_KEYS else "unknown",
                "message": data.tables["messages"].get(code, code),
            }
        )
    return details
