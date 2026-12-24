"""Schalter: Auswahlfelder mit echtem Ein/Aus-Paar."""
from __future__ import annotations

from typing import Any

from homeassistant.components.switch import SwitchEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BayrolConfigEntry
from .entity import BayrolEntity, setup_platform, wire_code


async def async_setup_entry(
    hass: HomeAssistant,
    entry: BayrolConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Legt die Schalter an."""
    setup_platform(hass, entry, async_add_entities, "switch", BayrolSwitch)


class BayrolSwitch(BayrolEntity, SwitchEntity):
    """Ein zweiwertiger Parameter."""

    _platform = "switch"

    @property
    def is_on(self) -> bool | None:
        """Eingeschaltet, unbekannt bei einem fremden Code."""
        raw = str(self._raw)
        if raw == self.point["on"]:
            return True
        return False if raw == self.point["off"] else None

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Einschalten."""
        await self._async_write(wire_code(self.point["on"]))

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Ausschalten."""
        await self._async_write(wire_code(self.point["off"]))
