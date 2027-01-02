"""Integration Bayrol PoolAccess."""
from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
import logging
from typing import Any

import attr

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import ConfigEntryAuthFailed, ConfigEntryNotReady
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.dispatcher import async_dispatcher_send
from homeassistant.helpers.storage import Store
from homeassistant.util.hass_dict import HassKey

from .const import (
    CONF_APPLY_DEFAULTS,
    CONF_BOX,
    CONF_EXTRA,
    CONF_ENABLE_WRITE,
    CONF_HELP_ATTRIBUTE,
    CONF_MODEL,
    CONF_SERIAL,
    CONF_TOKEN,
    CONNECT_TIMEOUT,
    DEFAULT_BOX,
    DEFAULT_EXTRA,
    DEFAULT_ENABLE_WRITE,
    DEFAULT_HELP_ATTRIBUTE,
    DOMAIN,
    MODEL_DATA,
    EXTRA_RATE,
    PLATFORMS,
    PM5_MODELS,
    REFRESH_MIN_INTERVAL,
    SCAN_START_DELAY,
    SIGNAL_UPDATE,
    STANDARD_RATE,
    STORAGE_VERSION,
)
from .data_loader import load_tables
from .entity import unique_id
from .hub import BayrolHub
from .standard import RETIRED_0_4_1, active_ids, default_on

_LOGGER = logging.getLogger(__name__)

# Mehrere Geraete fragen weitere Datenpunkte nacheinander ab, um das Portal
# nicht zu belasten.
EXTRA_LOCK: HassKey[asyncio.Lock] = HassKey(f"{DOMAIN}_extra_lock")

# Kommen ohne Erkennung dazu: aktuelle Meldung und Meldungsliste
ALWAYS = {"9", "10"}


@dataclass
class BayrolData:
    """Laufzeitdaten eines Eintrags."""

    hub: BayrolHub
    model: str
    device_key: str
    tables: dict[str, Any]
    write_enabled: bool
    extra: bool
    discovered: set[str] = field(default_factory=set)
    # PoolManager 5: passt laut Geraet nicht zur Ausstattung ("valid":false)
    invalid: set[str] = field(default_factory=set)
    # Erkennung sichern oder verwerfen, gesetzt bei der Einrichtung
    save: Callable[[], Awaitable[None]] | None = None
    forget: Callable[[], None] | None = None


type BayrolConfigEntry = ConfigEntry[BayrolData]


def discovery_store(hass: HomeAssistant, entry_id: str) -> Store[dict[str, Any]]:
    """Speicher fuer die Datenpunkte, die das Geraet beantwortet hat."""
    return Store(hass, STORAGE_VERSION, f"{DOMAIN}.{entry_id}")


async def async_migrate_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Schaltet einmalig ab, was nicht mehr ab Werk aktiv ist."""
    if entry.version > 1:
        return False
    if entry.minor_version < 2:
        registry = er.async_get(hass)
        retired = {f"{entry.data[CONF_SERIAL]}_{key}" for key in RETIRED_0_4_1}
        for item in er.async_entries_for_config_entry(registry, entry.entry_id):
            if item.unique_id in retired and item.disabled_by is None:
                registry.async_update_entity(
                    item.entity_id, disabled_by=er.RegistryEntryDisabler.INTEGRATION
                )
        hass.config_entries.async_update_entry(entry, minor_version=2)
    if entry.minor_version < 3:
        # 0.5.0 bis 0.5.2-beta.1 schalteten beim PoolManager alle Werte bis zur
        # Ebene Kunde ein
        if (model := entry.data[CONF_MODEL]) in PM5_MODELS:
            serial = entry.data[CONF_SERIAL]
            keep = {f"{serial}_{topic_id}" for topic_id in active_ids(model, False)}
            registry = er.async_get(hass)
            for item in er.async_entries_for_config_entry(registry, entry.entry_id):
                if (
                    item.disabled_by is None
                    and item.unique_id not in keep
                    and not item.unique_id.startswith(f"{serial}_std_")
                ):
                    registry.async_update_entity(
                        item.entity_id, disabled_by=er.RegistryEntryDisabler.INTEGRATION
                    )
        hass.config_entries.async_update_entry(entry, minor_version=3)
    return True


async def async_setup_entry(hass: HomeAssistant, entry: BayrolConfigEntry) -> bool:
    """Richtet einen Eintrag ein."""
    model = entry.data[CONF_MODEL]
    device_key = MODEL_DATA[model]
    options = entry.options
    tables = await hass.async_add_executor_job(
        load_tables,
        model,
        device_key,
        entry.data.get(CONF_BOX, DEFAULT_BOX),
        hass.config.language,
        options.get(CONF_HELP_ATTRIBUTE, DEFAULT_HELP_ATTRIBUTE),
    )
    store = discovery_store(hass, entry.entry_id)
    saved = await store.async_load() or {}

    hub = BayrolHub(hass, entry.data[CONF_SERIAL], entry.data[CONF_TOKEN])
    data = BayrolData(
        hub=hub,
        model=model,
        device_key=device_key,
        tables=tables,
        write_enabled=options.get(CONF_ENABLE_WRITE, DEFAULT_ENABLE_WRITE),
        extra=options.get(CONF_EXTRA, DEFAULT_EXTRA),
        discovered=set(saved.get("ids", ())),
        invalid=set(saved.get("invalid", ())),
    )
    # Ohne die Option bleiben weitere Datenpunkte unbeachtet
    known = {
        point["id"] for point in tables["points"] if data.extra or point["active"]
    }
    needed = {
        topic
        for point in tables["standard"]
        for topic in (point.get("source", point["id"]), *point.get("also", ()))
    } | {
        # Meldungen des Automatic kommen gesammelt ueber die Meldungsliste
        point["id"]
        for point in tables["points"]
        if point["active"]
        and (device_key == "poolmanager" or point["kind"] != "meldung")
    }
    scan = {"complete": bool(saved.get("complete")), "last": 0.0}
    # Schon abgefragt, damit ein Neustart die Erstabfrage nur fortsetzt
    asked: set[str] = set(saved.get("asked", ()))
    # Vor 0.5.0 fehlt die Angabe, was zur Ausstattung passt: einmal neu abfragen
    recheck = device_key == "poolmanager" and bool(saved) and "invalid" not in saved
    if recheck:
        scan["complete"] = False
        asked.clear()

    @callback
    def _snapshot() -> dict[str, Any]:
        return {
            "ids": sorted(data.discovered),
            **({} if recheck else {"invalid": sorted(data.invalid)}),
            "complete": scan["complete"],
            "asked": [] if scan["complete"] else sorted(asked),
        }

    async def _save() -> None:
        await store.async_save(_snapshot())

    @callback
    def _forget() -> None:
        data.discovered.clear()
        data.invalid.clear()
        asked.clear()
        scan["complete"] = False

    @callback
    def _block_done(block: list[str]) -> None:
        asked.update(block)
        store.async_delay_save(_snapshot, 5)

    data.save, data.forget = _save, _forget

    @callback
    def _new_id(topic_id: str) -> None:
        if device_key == "poolmanager" and topic_id in known:
            fits = (hub.payload(topic_id) or {}).get("valid") is not False
            (data.invalid.discard if fits else data.invalid.add)(topic_id)
        if topic_id in known and topic_id not in data.discovered:
            data.discovered.add(topic_id)
            store.async_delay_save(_snapshot, 30)
            async_dispatcher_send(
                hass, SIGNAL_UPDATE.format(entry.entry_id), topic_id
            )

    async def _refresh() -> None:
        """Angezeigte Werte abfragen, die Standardwerte zuerst."""
        order = [*sorted(needed), *sorted(hub.watched - needed)]
        if await hub.async_prime(order, STANDARD_RATE) and device_key == "poolmanager":
            # Antworten abwarten, dann steht fest, was zur Ausstattung passt
            await asyncio.sleep(10)
            _enable_defaults(hass, entry)

    async def _scan() -> None:
        """Nach der Einrichtung weitere Datenpunkte suchen."""
        delay = SCAN_START_DELAY
        if scan["last"]:
            # Nach einem Abbruch spaeter fortsetzen statt sofort
            delay = max(delay, scan["last"] + REFRESH_MIN_INTERVAL - hass.loop.time())
        await asyncio.sleep(delay)
        async with hass.data.setdefault(EXTRA_LOCK, asyncio.Lock()):
            await _refresh_extra()

    async def _refresh_extra() -> None:
        nonlocal recheck
        scan["last"] = hass.loop.time()
        rest = [
            point["id"]
            for point in tables["points"]
            if (recheck or point["id"] not in data.discovered)
            and point["id"] not in asked
            and point["id"] not in ALWAYS
            and point["id"] not in needed
            and point["published"]
        ]
        _LOGGER.info("Erstabfrage: %d Datenpunkte im Hintergrund", len(rest))
        if await hub.async_scan(rest, EXTRA_RATE, _block_done):
            await asyncio.sleep(10)
            scan["complete"] = True
            recheck = False
            await _save()
            if device_key == "poolmanager":
                _enable_defaults(hass, entry)
            _LOGGER.info("%d Datenpunkte haben geantwortet", len(data.discovered))

    refresh_task: asyncio.Task | None = None
    scan_task: asyncio.Task | None = None

    @callback
    def _start_refresh() -> None:
        # Nach jeder Verbindung alle angezeigten Werte neu holen, auch wenn die
        # Erstabfrage noch laeuft
        nonlocal refresh_task, scan_task
        if refresh_task is not None:
            refresh_task.cancel()
        refresh_task = entry.async_create_background_task(
            hass, _refresh(), f"{DOMAIN}_refresh"
        )
        # Beim Automatic sind alle Entitaeten schon angelegt
        if not data.extra or scan["complete"] or device_key != "poolmanager":
            return
        if scan_task is None or scan_task.done():
            scan_task = entry.async_create_background_task(
                hass, _scan(), f"{DOMAIN}_scan"
            )

    hub.on_new_id = _new_id
    hub.watch(needed)
    if not await hub.async_connect(CONNECT_TIMEOUT):
        await hub.async_disconnect()
        if hub.auth_failed:
            raise ConfigEntryAuthFailed(hub.last_error)
        raise ConfigEntryNotReady(hub.last_error)

    entry.runtime_data = data
    _remove_stale_entities(hass, entry)
    if device_key != "poolmanager":
        # Beim PoolManager 5 erst nach der Erstabfrage
        _enable_defaults(hass, entry)
    if entry.data.get(CONF_APPLY_DEFAULTS):
        _apply_defaults(hass, entry)
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    hub.on_auth_failed = lambda: entry.async_start_reauth(hass)
    hub.on_connected = _start_refresh
    _start_refresh()
    entry.async_on_unload(entry.add_update_listener(_async_reload))
    return True


async def async_unload_entry(hass: HomeAssistant, entry: BayrolConfigEntry) -> bool:
    """Entlaedt einen Eintrag."""
    if not await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        return False
    data = entry.runtime_data
    await data.hub.async_disconnect()
    if data.extra and data.save:
        await data.save()
    return True


async def async_remove_entry(hass: HomeAssistant, entry: BayrolConfigEntry) -> None:
    """Raeumt den Speicher auf, wenn der Eintrag geloescht wird."""
    await discovery_store(hass, entry.entry_id).async_remove()


def _points(data: BayrolData) -> list[dict[str, Any]]:
    """Alle Datenpunkte, fuer die es Entitaeten geben kann."""
    return data.tables["standard"] + [
        point for point in data.tables["points"] if data.extra or point["active"]
    ]


@callback
def _apply_defaults(hass: HomeAssistant, entry: BayrolConfigEntry) -> None:
    """Setzt einmalig alle Entitaeten auf die Voreinstellung.

    Laeuft nach der Einrichtung und nach "Neu konfigurieren". Home Assistant
    merkt sich geloeschte Entitaeten samt Zustand. Ohne diesen Schritt kaemen
    beim erneuten Hinzufuegen die frueher aktiven Entitaeten zurueck.
    """
    data = entry.runtime_data
    registry = er.async_get(hass)
    for point in _points(data):
        key = (point["platform"], DOMAIN, unique_id(data.hub.serial, point))
        # Was beim PoolManager 5 zur Ausstattung passt, zeigt erst die Erstabfrage
        unknown = data.device_key == "poolmanager" and not point.get("standard")
        disabled_by = (
            None
            if default_on(data.device_key, point)
            and not (unknown and point["id"] not in data.discovered)
            and point["id"] not in data.invalid
            else er.RegistryEntryDisabler.INTEGRATION
        )
        if entity_id := registry.async_get_entity_id(*key):
            registry.async_update_entity(entity_id, disabled_by=disabled_by)
        elif hasattr(deleted := registry.deleted_entities.get(key), "disabled_by"):
            # Eigene Namen und IDs bleiben erhalten
            registry.deleted_entities[key] = attr.evolve(
                deleted, disabled_by=disabled_by
            )
    hass.config_entries.async_update_entry(
        entry,
        data={k: v for k, v in entry.data.items() if k != CONF_APPLY_DEFAULTS},
    )


@callback
def _remove_stale_entities(hass: HomeAssistant, entry: BayrolConfigEntry) -> None:
    """Entfernt Entitaeten, die es nicht mehr gibt, damit ihre IDs frei werden."""
    data = entry.runtime_data
    points = _points(data)
    valid = {(p["platform"], unique_id(data.hub.serial, p)) for p in points}
    registry = er.async_get(hass)
    for item in er.async_entries_for_config_entry(registry, entry.entry_id):
        if (item.domain, item.unique_id) not in valid:
            registry.async_remove(item.entity_id)


@callback
def _enable_defaults(hass: HomeAssistant, entry: BayrolConfigEntry) -> None:
    """Schaltet ein, was seit dieser Version ab Werk aktiv ist."""
    data = entry.runtime_data
    active = {
        unique_id(data.hub.serial, p)
        for p in _points(data)
        if default_on(data.device_key, p)
        and p["id"] not in data.invalid
        # PoolManager: nur, was das Geraet seit dem Start beantwortet hat
        and (
            data.device_key != "poolmanager"
            or p.get("standard")
            or data.hub.payload(p["id"]) is not None
        )
    }
    registry = er.async_get(hass)
    for item in er.async_entries_for_config_entry(registry, entry.entry_id):
        if (
            item.unique_id in active
            and item.disabled_by is er.RegistryEntryDisabler.INTEGRATION
        ):
            # Vom Nutzer deaktivierte Entitaeten tragen eine andere Kennung und
            # bleiben aus.
            registry.async_update_entity(item.entity_id, disabled_by=None)


async def _async_reload(hass: HomeAssistant, entry: BayrolConfigEntry) -> None:
    await hass.config_entries.async_reload(entry.entry_id)
