"""Auswahlfelder."""
from __future__ import annotations

from typing import Any

from homeassistant.components.select import SelectEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BayrolConfigEntry, BayrolData
from .entity import BayrolEntity, setup_platform, wire_code


async def async_setup_entry(
    hass: HomeAssistant,
    entry: BayrolConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Legt die Auswahlfelder an."""
    setup_platform(hass, entry, async_add_entities, "select", BayrolSelect)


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
