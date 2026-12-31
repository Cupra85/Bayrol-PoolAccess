"""Diagnosedaten ohne Zugangsdaten und Seriennummer."""
from __future__ import annotations

from collections import Counter
from typing import Any

from homeassistant.core import HomeAssistant

from . import BayrolConfigEntry
from .const import CONF_BOX


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: BayrolConfigEntry
) -> dict[str, Any]:
    """Technischer Zustand, keine Messwerte."""
    data = entry.runtime_data
    known = {
        topic
        for point in (*data.tables["points"], *data.tables["standard"])
        for topic in (point.get("source", point["id"]), *point.get("also", ()))
    }
    return {
        "modell": data.model,
        "smart_easy_box": entry.data.get(CONF_BOX),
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
