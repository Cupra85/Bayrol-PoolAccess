"""Integration Bayrol PoolAccess."""
from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
import logging
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import ConfigEntryAuthFailed, ConfigEntryNotReady
from homeassistant.helpers.dispatcher import async_dispatcher_send
from homeassistant.helpers.storage import Store

from .const import (
    CONF_ALL_DATAPOINTS,
    CONF_ENABLE_WRITE,
    CONF_HELP_ATTRIBUTE,
    CONF_MODEL,
    CONF_SERIAL,
    CONF_TOKEN,
    CONNECT_TIMEOUT,
    DEFAULT_ALL_DATAPOINTS,
    DEFAULT_ENABLE_WRITE,
    DEFAULT_HELP_ATTRIBUTE,
    DOMAIN,
    MODEL_DATA,
    PLATFORMS,
    REFRESH_MIN_INTERVAL,
    SIGNAL_UPDATE,
    STORAGE_VERSION,
)
from .data_loader import load_tables
from .hub import BayrolHub

_LOGGER = logging.getLogger(__name__)

# Werden nicht einzeln angefragt: Meldungen kommen ueber Topic 10
ALWAYS = {"1", "9", "10"}


@dataclass
class BayrolData:
    """Laufzeitdaten eines Eintrags."""

    hub: BayrolHub
    model: str
    device_key: str
    tables: dict[str, Any]
    write_enabled: bool
    all_datapoints: bool
    discovered: set[str] = field(default_factory=set)


type BayrolConfigEntry = ConfigEntry[BayrolData]


def discovery_store(hass: HomeAssistant, entry_id: str) -> Store[dict[str, Any]]:
    """Speicher fuer die Datenpunkte, die das Geraet beantwortet hat."""
    return Store(hass, STORAGE_VERSION, f"{DOMAIN}.{entry_id}")


async def async_setup_entry(hass: HomeAssistant, entry: BayrolConfigEntry) -> bool:
    """Richtet einen Eintrag ein."""
    model = entry.data[CONF_MODEL]
    device_key, variant = MODEL_DATA[model]
    options = entry.options
    tables = await hass.async_add_executor_job(
        load_tables,
        device_key,
        variant,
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
        all_datapoints=options.get(CONF_ALL_DATAPOINTS, DEFAULT_ALL_DATAPOINTS),
        discovered=set(saved.get("ids", ())),
    )
    known = {point["id"] for point in tables["points"]}
    scan = {"complete": bool(saved.get("complete")), "last": 0.0}

    @callback
    def _snapshot() -> dict[str, Any]:
        return {"ids": sorted(data.discovered), "complete": scan["complete"]}

    @callback
    def _new_id(topic_id: str) -> None:
        if topic_id in known and topic_id not in data.discovered:
            data.discovered.add(topic_id)
            store.async_delay_save(_snapshot, 30)
            async_dispatcher_send(
                hass, SIGNAL_UPDATE.format(entry.entry_id), topic_id
            )

    async def _refresh() -> None:
        """Erkannte Werte abfragen, beim ersten Mal auch die uebrigen."""
        if not await hub.async_prime(sorted(data.discovered | (ALWAYS & known))):
            return
        if scan["complete"]:
            return
        rest = [
            point["id"]
            for point in tables["points"]
            if point["id"] not in data.discovered
            and point["id"] not in ALWAYS
            and (point["published"] if device_key == "pm5" else point["kind"] != "meldung")
        ]
        _LOGGER.info("Erstabfrage: %d Datenpunkte im Hintergrund", len(rest))
        if await hub.async_prime(rest):
            await asyncio.sleep(10)
            scan["complete"] = True
            await store.async_save(_snapshot())
            _LOGGER.info("%d Datenpunkte haben geantwortet", len(data.discovered))

    refresh_task: asyncio.Task | None = None

    @callback
    def _start_refresh() -> None:
        nonlocal refresh_task
        now = hass.loop.time()
        running = refresh_task is not None and not refresh_task.done()
        if running or (scan["last"] and now - scan["last"] < REFRESH_MIN_INTERVAL):
            return
        scan["last"] = now
        refresh_task = entry.async_create_background_task(
            hass, _refresh(), f"{DOMAIN}_refresh"
        )

    hub.on_new_id = _new_id
    if not await hub.async_connect(CONNECT_TIMEOUT):
        await hub.async_disconnect()
        if hub.auth_failed:
            raise ConfigEntryAuthFailed(hub.last_error)
        raise ConfigEntryNotReady(hub.last_error)

    entry.runtime_data = data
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
    await entry.runtime_data.hub.async_disconnect()
    return True


async def async_remove_entry(hass: HomeAssistant, entry: BayrolConfigEntry) -> None:
    """Raeumt den Speicher auf, wenn der Eintrag geloescht wird."""
    await discovery_store(hass, entry.entry_id).async_remove()


async def _async_reload(hass: HomeAssistant, entry: BayrolConfigEntry) -> None:
    await hass.config_entries.async_reload(entry.entry_id)
