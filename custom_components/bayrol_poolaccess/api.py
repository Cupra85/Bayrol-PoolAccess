"""Zugang zum Bayrol-PoolAccess-Portal ueber den App-Link-Code."""
from __future__ import annotations

import asyncio
import logging
from typing import Any

import aiohttp

from .const import API_URL

_LOGGER = logging.getLogger(__name__)


class BayrolAuthError(Exception):
    """Der App-Link-Code wurde nicht akzeptiert."""


class BayrolConnectionError(Exception):
    """Das Portal war nicht erreichbar."""


async def async_resolve_link_code(
    session: aiohttp.ClientSession, code: str
) -> tuple[str, str]:
    """Loest einen App-Link-Code in Zugangstoken und Seriennummer auf.

    Gibt (access_token, device_serial) zurueck.
    """
    code = code.strip()
    try:
        async with asyncio.timeout(30):
            async with session.get(API_URL, params={"code": code}) as resp:
                if resp.status in (401, 403):
                    raise BayrolAuthError(f"HTTP {resp.status}")
                resp.raise_for_status()
                try:
                    data: Any = await resp.json(content_type=None)
                except (ValueError, aiohttp.ContentTypeError) as err:
                    raise BayrolAuthError("Antwort war kein JSON") from err
    except (TimeoutError, asyncio.TimeoutError) as err:
        raise BayrolConnectionError("Zeitueberschreitung") from err
    except aiohttp.ClientError as err:
        raise BayrolConnectionError(str(err)) from err

    if isinstance(data, list):
        data = data[0] if data else {}
    if not isinstance(data, dict):
        raise BayrolAuthError("Unerwartete Antwortstruktur")

    token = data.get("accessToken") or data.get("access_token")
    serial = data.get("deviceSerial") or data.get("device_serial") or data.get("serial")

    if not token or not serial:
        # Das Portal meldet Fehler teils mit HTTP 200.
        raise BayrolAuthError(str(data.get("error") or data.get("message") or data))

    return str(token), str(serial)
