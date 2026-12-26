"""Ereignis fuer jede neu auftretende Meldung."""
from __future__ import annotations

from homeassistant.components.event import EventEntity
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BayrolConfigEntry
from .entity import BayrolEntity, message_details, setup_platform
from .standard import MESSAGE_KEYS


async def async_setup_entry(
    hass: HomeAssistant,
    entry: BayrolConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Legt das Meldungsereignis an."""
    setup_platform(hass, entry, async_add_entities, "event", BayrolMessageEvent)


class BayrolMessageEvent(BayrolEntity, EventEntity):
    """Meldet jede Meldung einmal, sobald sie in der Liste auftaucht."""

    _platform = "event"
    _attr_icon = "mdi:message-flash"
    _attr_event_types = sorted(set(MESSAGE_KEYS.values()))
    _active: frozenset[str] = frozenset()

    async def async_added_to_hass(self) -> None:
        """Auf die Meldungsliste hoeren und den Stand uebernehmen."""
        await super().async_added_to_hass()
        self.async_on_remove(self.hub.add_listener(self._listen_id, self._check))
        self._check()

    @callback
    def _check(self) -> None:
        if self._payload is None:
            return
        messages = message_details(self.data, self._raw)
        for message in messages:
            if message["code"] in self._active or message["key"] not in self.event_types:
                continue
            self._trigger_event(
                message["key"],
                {name: message[name] for name in ("code", "type", "message")},
            )
            self.async_write_ha_state()
        self._active = frozenset(message["code"] for message in messages)

    @property
    def extra_state_attributes(self) -> None:
        """Keine weiteren Attribute."""
        return None
