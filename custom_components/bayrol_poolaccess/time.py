"""Uhrzeiten des PoolManager 5."""
from __future__ import annotations

from datetime import time

from homeassistant.components.time import TimeEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BayrolConfigEntry
from .entity import BayrolEntity, setup_platform
from .hub import clock_text


async def async_setup_entry(
    hass: HomeAssistant,
    entry: BayrolConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Legt die Uhrzeiten an."""
    setup_platform(hass, entry, async_add_entities, "time", BayrolTime)


class BayrolTime(BayrolEntity, TimeEntity):
    """Ein- oder Ausschaltzeit.

    Nutzlast: {"t":"25.8502","h":8,"min":30,"s":0,"use_seconds":false,...}
    """

    _platform = "time"

    @property
    def native_value(self) -> time | None:
        """Aktuelle Uhrzeit, 24:00 als 00:00."""
        try:
            hour, minute, second = (int(part) for part in str(self._raw).split(":"))
            return time(hour % 24, minute, second)
        except ValueError:
            return None

    async def async_set_value(self, value: time) -> None:
        """Uhrzeit setzen."""
        seconds = bool((self._payload or {}).get("use_seconds"))
        body = {
            "h": value.hour,
            "min": value.minute,
            "s": value.second if seconds else 0,
            "use_seconds": seconds,
        }
        await self._async_write(clock_text(body), body=body)
