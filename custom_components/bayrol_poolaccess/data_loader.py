"""Laedt die Datentabellen. Alle Funktionen lesen Dateien: nur im Executor aufrufen."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .const import LANGUAGES
from .standard import STANDARD, active_ids

_DATA = Path(__file__).parent / "data"


def _read(name: str) -> Any:
    return json.loads((_DATA / name).read_text(encoding="utf-8"))


def load_tables(
    model: str,
    device_key: str,
    variant: str | None,
    box: bool,
    language: str,
    with_help: bool,
) -> dict[str, Any]:
    """Liest alles, was ein Geraet zur Laufzeit braucht."""
    lang = (language or "en").split("-")[0]
    if lang not in LANGUAGES:
        lang = "en"
    table = _read(f"{device_key}.json")
    points = [
        point
        for point in table["datapoints"]
        if variant is None
        or point.get("variant") in ("both", "beide", "unbestimmt", variant)
    ]
    by_id = {point["id"]: point for point in table["datapoints"]}
    standard = []
    for topic_id, changes in STANDARD[model].items():
        source = changes.get("source", topic_id)
        standard.append(
            {
                **by_id.get(source, {"unit": None, "scale": 1, "decimals": 0}),
                "default": None,
                "role": "variable",
                **changes,
                "id": topic_id,
                "tkey": f"std_{changes['key']}",
                "standard": True,
            }
        )
    # Weitere Datenpunkte duerfen keine Standard-ID belegen
    taken = {(point["platform"], point["key"]) for point in standard}
    points = [
        {**point, "key": f"{point['key']}_{point['id'].replace('.', '_')}"}
        if (point["platform"], point["key"]) in taken
        else point
        for point in points
        if point["id"] not in STANDARD[model]
    ]
    active = active_ids(model, box)
    for point in (*standard, *points):
        point["active"] = point["id"] in active
    help_texts: dict[str, str] = {}
    if with_help:
        prefix = f"{device_key}:"
        help_texts = {
            key.removeprefix(prefix): text
            for key, text in _read(f"help/{lang}.json").items()
            if key.startswith(prefix)
        }
    return {
        "meta": table["meta"],
        "standard": standard,
        "points": points,
        "options": _read(f"{device_key}_options.json")[lang],
        "messages": (
            _read("automatic_messages.json")[lang] if device_key == "automatic" else {}
        ),
        "help": help_texts,
    }
