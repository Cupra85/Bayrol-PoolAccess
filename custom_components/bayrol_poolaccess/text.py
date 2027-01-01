"""Textfelder des PoolManager 5: Namen und Wochentage."""
from __future__ import annotations

import re
from typing import Any

from homeassistant.components.text import TextEntity
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import BayrolConfigEntry, BayrolData
from .const import DOMAIN
from .entity import BayrolEntity, setup_platform

# Die Firmware uebernimmt hoechstens 25 Byte einschliesslich Endezeichen
MAX_BYTES = 24


async def async_setup_entry(
    hass: HomeAssistant,
    entry: BayrolConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Legt die Textfelder an."""
    setup_platform(hass, entry, async_add_entities, "text", _create)


def _create(data: BayrolData, point: dict[str, Any]) -> TextEntity:
    if point["kind"] == "wochentage":
        return BayrolWeekdays(data, point)
    return BayrolText(data, point)


class BayrolText(BayrolEntity, TextEntity):
    """Name eines Ausgangs oder Eingangs."""

    _platform = "text"
    _attr_native_max = MAX_BYTES

    @property
    def native_value(self) -> str | None:
        """Aktueller Name."""
        return None if self._raw is None else str(self._raw)[:MAX_BYTES]

    async def async_set_value(self, value: str) -> None:
        """Name setzen. Umlaute belegen zwei Byte."""
        if len(value.encode()) > MAX_BYTES:
            raise ServiceValidationError(
                translation_domain=DOMAIN, translation_key="text_too_long"
            )
        await self._async_write(value)


class BayrolWeekdays(BayrolEntity, TextEntity):
    """Wochentage einer Zeitschaltuhr, z. B. "Montag, Mittwoch".

    Beim Schreiben genuegen die ersten zwei Buchstaben: "Mo, Mi". Ein leeres
    Feld waehlt alle Tage ab.
    """

    _platform = "text"
    _attr_native_max = 100

    @property
    def native_value(self) -> str | None:
        """Gewaehlte Tage."""
        if (raw := self._raw) is None:
            return None
        codes = raw if isinstance(raw, list) else str(raw).split(",")
        names = (str(code).strip() for code in codes)
        return ", ".join(self._text(c) for c in names if c in self.point["options"])

    async def async_set_value(self, value: str) -> None:
        """Tage setzen."""
        labels = {code: self._text(code).lower() for code in self.point["options"]}
        chosen = set()
        for word in re.split(r"[\s,;]+", value.lower()):
            if not word:
                continue
            found = [c for c, name in labels.items() if name.startswith(word)]
            if len(word) < 2 or len(found) != 1:
                raise ServiceValidationError(
                    translation_domain=DOMAIN,
                    translation_key="unknown_weekday",
                    translation_placeholders={"word": word},
                )
            chosen.add(found[0])
        await self._async_write([int(code) for code in labels if code in chosen])
