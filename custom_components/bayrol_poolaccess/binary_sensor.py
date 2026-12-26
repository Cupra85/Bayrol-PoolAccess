"""Meldungen und Alarme."""
from __future__ import annotations

from typing import Any

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BayrolConfigEntry, BayrolData
from .entity import BayrolEntity, message_codes, setup_platform


async def async_setup_entry(
    hass: HomeAssistant,
    entry: BayrolConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Legt die Binaersensoren an."""
    setup_platform(hass, entry, async_add_entities, "binary_sensor", _create)


def _create(data: BayrolData, point: dict[str, Any]) -> BinarySensorEntity:
    if point.get("standard"):
        return BayrolContact(data, point)
    if data.device_key == "automatic":
        return BayrolMessage(data, point)
    return BayrolAlarm(data, point)


class BayrolContact(BayrolEntity, BinarySensorEntity):
    """Zweiwertiger Zustand mit festen Codes."""

    _platform = "binary_sensor"

    def __init__(self, data: BayrolData, point: dict[str, Any]) -> None:
        super().__init__(data, point)
        self._attr_device_class = BinarySensorDeviceClass(point["device_class"])

    @property
    def is_on(self) -> bool | None:
        """Ein, aus oder unbekannt."""
        code = str(self._raw)
        if code == self.point["off"]:
            return False
        # Ohne eigenen Ein-Code gilt alles andere als eingeschaltet
        on = self.point["on"]
        return True if on is None or code == on else None


class BayrolAlarm(BayrolEntity, BinarySensorEntity):
    """Alarm des PoolManager.

    Nutzlast: {"t":"8.2002","quit_required":true,"is_quit":false,"active":true,...}
    """

    _platform = "binary_sensor"
    _attr_device_class = BinarySensorDeviceClass.PROBLEM

    @property
    def is_on(self) -> bool | None:
        """Alarm aktiv."""
        if (payload := self._payload) is None:
            return None
        value = payload.get("active", payload.get("v"))
        if value is None:
            return None
        return str(value).lower() not in ("0", "false", "")

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Quittierung und Modul."""
        attrs = super().extra_state_attributes
        for key in ("quit_required", "is_quit", "module"):
            if key in (self._payload or {}):
                attrs[key] = self._payload[key]
        return attrs


class BayrolMessage(BayrolEntity, BinarySensorEntity):
    """Meldung des Automatic, aktiv solange ihr Code in Topic 10 steht."""

    _platform = "binary_sensor"
    _attr_device_class = BinarySensorDeviceClass.PROBLEM

    @property
    def is_on(self) -> bool:
        """Code in der Liste."""
        return self.topic_id in message_codes(self._raw)
