"""Laedt die Datentabellen. Alle Funktionen lesen Dateien: nur im Executor aufrufen."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .const import LANGUAGES

_DATA = Path(__file__).parent / "data"


def _read(name: str) -> Any:
    return json.loads((_DATA / name).read_text(encoding="utf-8"))


def load_tables(
    device_key: str, variant: str | None, language: str, with_help: bool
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
        "points": points,
        "options": _read(f"{device_key}_options.json")[lang],
        "messages": (
            _read("automatic_messages.json")[lang] if device_key == "automatic" else {}
        ),
        "help": help_texts,
    }
