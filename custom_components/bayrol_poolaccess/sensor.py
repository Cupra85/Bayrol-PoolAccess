"""Sensoren."""
from __future__ import annotations

from typing import Any

from homeassistant.components.sensor import (
    DEVICE_CLASS_UNITS,
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BayrolConfigEntry, BayrolData
from .const import TOPIC_MESSAGE, TOPIC_MESSAGE_LIST
from .entity import BayrolEntity, message_codes, message_details, setup_platform


async def async_setup_entry(
    hass: HomeAssistant,
    entry: BayrolConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Legt die Sensoren an."""
    setup_platform(hass, entry, async_add_entities, "sensor", _create)


def _create(data: BayrolData, point: dict[str, Any]) -> BayrolSensor:
    special = {
        TOPIC_MESSAGE: BayrolMessageSensor,
        TOPIC_MESSAGE_LIST: BayrolMessageCountSensor,
    }
    if point["kind"] == "meldungstexte":
        return BayrolMessagesSensor(data, point)
    if point["id"] in special:
        return special[point["id"]](data, point)
    if point["kind"] == "zahl":
        return BayrolNumberSensor(data, point)
    if point["kind"] == "auswahl":
        return BayrolEnumSensor(data, point)
    return BayrolTextSensor(data, point)


class BayrolSensor(BayrolEntity, SensorEntity):
    """Gemeinsame Basis."""

    _platform = "sensor"


class BayrolNumberSensor(BayrolSensor):
    """Zahlenwert."""

    def __init__(self, data: BayrolData, point: dict[str, Any]) -> None:
        super().__init__(data, point)
        unit = {"l": "L", "l/h": "L/h", "days": "d", "Ohm": "Ω"}.get(
            point["unit"], point["unit"]
        )
        device_class = None
        if point["device_class"]:
            device_class = SensorDeviceClass(point["device_class"])
            if device_class is SensorDeviceClass.PH:
                unit = None
            elif unit not in DEVICE_CLASS_UNITS.get(device_class, set()):
                device_class = None
        # Fuellmengen in Gebinden sind kein Verbrauchszaehler
        if device_class is SensorDeviceClass.VOLUME:
            device_class = None
        self._attr_device_class = device_class
        self._attr_native_unit_of_measurement = unit
        if point["role"] != "parameter":
            self._attr_state_class = SensorStateClass.MEASUREMENT
        self._attr_suggested_display_precision = point["decimals"]

    @property
    def native_value(self) -> float | int | None:
        """Skalierter Messwert."""
        return self._scaled(self._raw)


class BayrolTextSensor(BayrolSensor):
    """Text oder Uhrzeit, so wie das Geraet sie sendet."""

    @property
    def native_value(self) -> str | None:
        """Text, auf die in Home Assistant erlaubte Laenge gekuerzt."""
        return None if self._raw is None else str(self._raw)[:255]


class BayrolEnumSensor(BayrolSensor):
    """Auswahlwert als Klartext. Mehrfachauswahlen werden aufgezaehlt."""

    @property
    def native_value(self) -> str | None:
        """Klartext des Codes."""
        if (raw := self._raw) is None:
            return None
        codes = raw if isinstance(raw, list) else str(raw).split(",")
        return ", ".join(self._text(str(code).strip()) for code in codes)[:255]

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Zusaetzlich der Rohwert."""
        return {**super().extra_state_attributes, "rohwert": self._raw}


class BayrolMessageSensor(BayrolSensor):
    """Wichtigste aktuelle Meldung aus Topic 9."""

    _attr_icon = "mdi:message-alert-outline"

    @property
    def native_value(self) -> str:
        """Meldungstext, '-' ohne Meldung."""
        codes = message_codes(self._raw)
        if not codes:
            return "-"
        return self.data.tables["messages"].get(codes[0], codes[0])[:255]

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Zusaetzlich der Meldungscode."""
        return {**super().extra_state_attributes, "code": self._raw}


class BayrolMessageCountSensor(BayrolSensor):
    """Anzahl aktiver Meldungen aus Topic 10, Texte als Attribut."""

    _attr_icon = "mdi:format-list-bulleted"
    _attr_state_class = SensorStateClass.MEASUREMENT

    @property
    def native_value(self) -> int:
        """Anzahl."""
        return len(message_codes(self._raw))

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Codes und Texte."""
        codes = message_codes(self._raw)
        texts = self.data.tables["messages"]
        return {
            **super().extra_state_attributes,
            "codes": codes,
            "meldungen": [texts.get(code, code) for code in codes],
        }


class BayrolMessagesSensor(BayrolSensor):
    """Alle aktiven Meldungen als Text."""

    _attr_icon = "mdi:message-bulleted"

    @property
    def native_value(self) -> str:
        """Meldungstexte, 'none' ohne Meldung."""
        messages = message_details(self.data, self._raw)
        text = ", ".join(message["message"] for message in messages) or "none"
        return text if len(text) <= 255 else f"{len(messages)} messages"

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Codes, Kennungen und Einzelheiten."""
        messages = message_details(self.data, self._raw)
        return {
            "message_codes": [message["code"] for message in messages],
            "message_keys": [message["key"] for message in messages],
            "data": messages,
        }
