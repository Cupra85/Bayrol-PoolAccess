"""Schreibbare Zahlenwerte."""
from __future__ import annotations

from typing import Any

from homeassistant.components.number import (
    NumberDeviceClass,
    NumberEntity,
    NumberMode,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BayrolConfigEntry, BayrolData
from .entity import BayrolEntity, setup_platform


async def async_setup_entry(
    hass: HomeAssistant,
    entry: BayrolConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Legt die Zahlenwerte an."""
    setup_platform(hass, entry, async_add_entities, "number", BayrolNumber)


class BayrolNumber(BayrolEntity, NumberEntity):
    """Ein Zahlenparameter des Geraets."""

    _platform = "number"
    _attr_mode = NumberMode.BOX

    def __init__(self, data: BayrolData, point: dict[str, Any]) -> None:
        super().__init__(data, point)
        self._attr_native_unit_of_measurement = point["unit"]
        if point.get("standard") and point["device_class"]:
            self._attr_device_class = NumberDeviceClass(point["device_class"])

    def _limit(self, which: str) -> float:
        """Grenze vom Geraet, sonst aus der Firmwaretabelle."""
        value = self._scaled((self._payload or {}).get(which))
        return float(self.point[which] if value is None else value)

    @property
    def native_step(self) -> float:
        """Schrittweite. Der PoolManager nennt sie selbst."""
        if self.data.device_key == "poolmanager" and (
            step := self._scaled((self._payload or {}).get("step"))
        ):
            return float(step)
        return self.point.get("step") or self.point["scale"]

    @property
    def native_min_value(self) -> float:
        """Untergrenze."""
        return self._limit("min")

    @property
    def native_max_value(self) -> float:
        """Obergrenze."""
        return self._limit("max")

    @property
    def native_value(self) -> float | None:
        """Aktueller Wert."""
        return self._scaled(self._raw)

    async def async_set_native_value(self, value: float) -> None:
        """Wert setzen."""
        await self._async_write(round(value / self.point["scale"]))
