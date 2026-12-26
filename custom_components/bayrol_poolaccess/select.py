"""Auswahlfelder."""
from __future__ import annotations

from typing import Any

from homeassistant.components.select import SelectEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BayrolConfigEntry, BayrolData
from .entity import BayrolEntity, setup_platform, wire_code
from .standard import (
    FILTRATION_MODES,
    FILTRATION_TOPICS,
    FLAG_NO_TEMPERATURE,
    FLAG_TEMPERATURE,
    FLAG_VARIABLE_PUMP,
    FLAGS_PUMP_OUTPUT,
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: BayrolConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Legt die Auswahlfelder an."""
    setup_platform(hass, entry, async_add_entities, "select", _create)


def _create(data: BayrolData, point: dict[str, Any]) -> SelectEntity:
    if point["kind"] == "stufen":
        return BayrolStepSelect(data, point)
    if point["kind"] == "filtration":
        return BayrolFiltrationSelect(data, point)
    return BayrolSelect(data, point)


class BayrolSelect(BayrolEntity, SelectEntity):
    """Auswahl. Per MQTT werden Textcodes uebertragen, z. B. 19.106 oder 7408."""

    _platform = "select"

    def __init__(self, data: BayrolData, point: dict[str, Any]) -> None:
        super().__init__(data, point)
        self._labels: dict[str, str] = {}
        for code in dict.fromkeys(point["options"]):
            label = self._text(code)
            # Gleiche Beschriftung fuer verschiedene Codes unterscheidbar machen
            if label in self._labels.values():
                label = f"{label} ({code})"
            self._labels[code] = label
        self._attr_options = list(self._labels.values())

    @property
    def current_option(self) -> str | None:
        """Aktuelle Auswahl."""
        return self._labels.get(str(self._raw))

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Zusaetzlich der Rohwert."""
        return {**super().extra_state_attributes, "rohwert": self._raw}

    async def async_select_option(self, option: str) -> None:
        """Auswahl setzen."""
        code = next(code for code, label in self._labels.items() if label == option)
        await self._async_write(wire_code(code))


class BayrolStepSelect(BayrolEntity, SelectEntity):
    """Zahlenwert, der in festen Stufen angeboten wird."""

    _platform = "select"

    def __init__(self, data: BayrolData, point: dict[str, Any]) -> None:
        super().__init__(data, point)
        first, last = point["steps"]
        # In Zehnteln rechnen, damit keine Rundungsreste entstehen
        self._values = [n / 10 for n in range(round(first * 10), round(last * 10) + 1)]
        self._attr_options = [str(value) for value in self._values]

    @property
    def current_option(self) -> str | None:
        """Die naechstgelegene Stufe."""
        if (value := self._scaled(self._raw)) is None:
            return None
        return str(min(self._values, key=lambda step: abs(step - value)))

    async def async_select_option(self, option: str) -> None:
        """Stufe setzen."""
        await self._async_write(round(float(option) / self.point["scale"]))


class BayrolFiltrationSelect(BayrolEntity, SelectEntity):
    """Betriebsart der Filterpumpe.

    Je nach Anlage fuehrt das Geraet einen von vier Datenpunkten: Pumpe mit
    fester oder variabler Drehzahl, jeweils mit oder ohne Temperaturfuehler.
    """

    _platform = "select"

    async def async_added_to_hass(self) -> None:
        """Auch auf Anlagenmerkmale und die uebrigen Datenpunkte hoeren."""
        await super().async_added_to_hass()
        for topic in self.point["also"]:
            self.async_on_remove(
                self.hub.add_listener(topic, self.async_write_ha_state)
            )

    def _flag(self, topic: str) -> bool:
        value = (self.hub.payload(topic) or {}).get("v")
        return str(value) in ("1", "1.0", "True")

    @property
    def _active(self) -> str | None:
        """Der Datenpunkt, der zu dieser Anlage passt."""
        if self._flag(FLAG_TEMPERATURE):
            sensor = True
        elif self._flag(FLAG_NO_TEMPERATURE):
            sensor = False
        else:
            return None
        variable = self._flag(FLAG_VARIABLE_PUMP)
        if not variable and not any(map(self._flag, FLAGS_PUMP_OUTPUT)):
            return None
        return FILTRATION_TOPICS[variable, sensor]

    @property
    def available(self) -> bool:
        """Nur mit einer vom Geraet gesteuerten Filterpumpe."""
        return self.hub.connected and self._active is not None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Das Thema, das zu dieser Anlage passt."""
        attrs = super().extra_state_attributes
        if self._active:
            attrs["topic"] = self.hub.topic_value(self._active)
        return attrs

    @property
    def _labels(self) -> dict[str, str]:
        return FILTRATION_MODES.get(self._active, {})

    @property
    def options(self) -> list[str]:
        """Betriebsarten dieser Anlage."""
        return list(self._labels.values())

    @property
    def current_option(self) -> str | None:
        """Aktuelle Betriebsart."""
        payload = self.hub.payload(self._active) if self._active else None
        return self._labels.get(str((payload or {}).get("v")))

    async def async_select_option(self, option: str) -> None:
        """Betriebsart setzen."""
        code = next(code for code, label in self._labels.items() if label == option)
        await self._async_write(wire_code(code), self._active)
