"""Diagnosedaten ohne Zugangsdaten und Seriennummer."""
from __future__ import annotations

from collections import Counter
from typing import Any

from homeassistant.core import HomeAssistant

from . import BayrolConfigEntry


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: BayrolConfigEntry
) -> dict[str, Any]:
    """Technischer Zustand, keine Messwerte."""
    data = entry.runtime_data
    known = {point["id"] for point in data.tables["points"]}
    return {
        "modell": data.model,
        "optionen": dict(entry.options),
        "tabelle": data.tables["meta"],
        "verbunden": data.hub.connected,
        "letzter_fehler": data.hub.last_error,
        "erkannt": sorted(data.discovered),
        "unbekannte_themen": sorted(data.hub.known_ids - known),
        "je_plattform": dict(
            Counter(
                point["platform"]
                for point in data.tables["points"]
                if point["id"] in data.discovered
            )
        ),
    }
