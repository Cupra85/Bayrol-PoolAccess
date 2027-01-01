"""MQTT-Anbindung an das Bayrol-PoolAccess-Portal."""
from __future__ import annotations

import asyncio
from collections.abc import Callable, Iterable
from dataclasses import dataclass
import json
import logging
import secrets
from typing import Any

import paho.mqtt.client as mqtt

from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.event import async_call_later

from .const import (
    DOMAIN,
    MAX_AUTH_FAILURES,
    MQTT_HOST,
    MQTT_KEEPALIVE,
    MQTT_PASSWORD,
    MQTT_PATH,
    MQTT_PORT,
    RECONNECT_MAX,
    RECONNECT_MIN,
    SCAN_BLOCK,
    SCAN_PAUSE,
    SCAN_PROBE_TIMEOUT,
    TOPIC_CHANGE,
    TOPIC_GET,
    TOPIC_PREFIX,
    TOPIC_SET,
    TOPIC_VALUE,
    WRITE_CHECKS,
)

_LOGGER = logging.getLogger(__name__)

CONNECTION = "__connection__"
# "Bad user name or password" und "Not authorized"
AUTH_CODES = (134, 135)


@dataclass
class PendingWrite:
    """Ein gesendeter Wert, den das Geraet noch nicht bestaetigt hat."""

    value: int | str
    # Letzter gemeldeter Stand, gilt wieder, wenn die Bestaetigung ausbleibt
    actual: dict[str, Any] | None
    # Ein frueherer Befehl war noch offen, der Portalstand kann also alt sein
    superseded: bool = False
    checks: int = 0
    confirmed: bool = False
    cancel: Callable[[], None] | None = None


def clock_text(payload: dict[str, Any]) -> str:
    """Uhrzeit des PoolManager als Text, z. B. 08:30:00."""
    return ":".join(f"{int(payload.get(key) or 0):02d}" for key in ("h", "min", "s"))


def _same(left: Any, right: Any) -> bool:
    """Vergleicht Werte. Codes als Text, denn 19.1 ist nicht 19.100."""
    if isinstance(left, (int, float)) and isinstance(right, (int, float)):
        return float(left) == float(right)
    return str(left) == str(right)


class BayrolHub:
    """Haelt die MQTT-Verbindung und den Zustand eines Geraets."""

    def __init__(self, hass: HomeAssistant, serial: str, token: str) -> None:
        self.hass = hass
        self.serial = serial
        self._token = token
        self.connected = False
        self.auth_failed = False
        self.last_error: str | None = None
        # Rueckrufe, laufen in der Ereignisschleife
        self.on_new_id: Callable[[str], None] | None = None
        self.on_connected: Callable[[], None] | None = None
        self.on_auth_failed: Callable[[], None] | None = None

        self._first_result = asyncio.Event()
        self._data: dict[str, dict[str, Any]] = {}
        self._listeners: dict[str, list[Callable[[], None]]] = {}
        self._pending: dict[str, PendingWrite] = {}
        # Nur diese Themen werden abonniert. Ein Abo auf alle Werte wuerde die
        # Verbindung mit Daten fuellen, die niemand anzeigt.
        self._topics: set[str] = {TOPIC_CHANGE}
        self._late: set[str] = set()
        self._ready: tuple[int | None, Any] | None = None
        self._last_write: float | None = None
        self._probe: tuple[str, asyncio.Event] | None = None
        self._client: mqtt.Client | None = None
        self._auth_failures = 0

    @property
    def _base(self) -> str:
        return f"{TOPIC_PREFIX}/{self.serial}"

    def topic_value(self, topic_id: str) -> str:
        """Vollstaendiges Thema eines Werts."""
        return f"{self._base}/{TOPIC_VALUE}/{topic_id}"

    # ----------------------------------------------------------- Verbindung
    def _create_client(self) -> mqtt.Client:
        """Legt den Client an. Laedt Zertifikate, darum im Executor."""
        client = mqtt.Client(
            mqtt.CallbackAPIVersion.VERSION2,
            client_id=f"user_{secrets.token_hex(4)}",
            transport="websockets",
            protocol=mqtt.MQTTv311,
            clean_session=True,
        )
        client.ws_set_options(path=MQTT_PATH)
        client.tls_set()
        client.username_pw_set(self._token, MQTT_PASSWORD)
        client.reconnect_delay_set(min_delay=RECONNECT_MIN, max_delay=RECONNECT_MAX)
        client.on_connect = self._on_connect
        client.on_subscribe = self._on_subscribe
        client.on_disconnect = self._on_disconnect
        client.on_message = self._on_message
        client.connect_async(MQTT_HOST, MQTT_PORT, MQTT_KEEPALIVE)
        client.loop_start()
        return client

    async def async_connect(self, timeout: float) -> bool:
        """Verbindet und wartet auf das erste Ergebnis."""
        self._client = await self.hass.async_add_executor_job(self._create_client)
        try:
            async with asyncio.timeout(timeout):
                await self._first_result.wait()
        except TimeoutError:
            self.last_error = self.last_error or "Zeitueberschreitung"
        return self.connected

    async def async_disconnect(self) -> None:
        """Trennt die Verbindung und beendet den Netzwerkthread."""
        for topic_id in list(self._pending):
            self._finish_write(topic_id)
        client, self._client = self._client, None
        self.connected = False
        if client is None:
            return

        def _stop() -> None:
            client.disconnect()
            client.loop_stop()

        await self.hass.async_add_executor_job(_stop)

    # ------------------------------------ Rueckrufe im Netzwerkthread von paho
    def _on_connect(self, client, userdata, flags, reason_code, properties) -> None:
        if reason_code.is_failure:
            self.hass.loop.call_soon_threadsafe(self._handle_connect, reason_code)
            return
        # Bereit ist die Verbindung erst, wenn die Abos bestaetigt sind. Sonst
        # gehen die ersten Antworten verloren.
        topics = [(self.topic_value(topic_id), 0) for topic_id in tuple(self._topics)]
        self._ready = (client.subscribe(topics)[1], reason_code)

    def _on_subscribe(self, client, userdata, mid, reason_codes, properties) -> None:
        if self._ready is not None and self._ready[0] == mid:
            reason_code, self._ready = self._ready[1], None
            self.hass.loop.call_soon_threadsafe(self._handle_connect, reason_code)

    def _on_disconnect(self, client, userdata, flags, reason_code, properties) -> None:
        self.hass.loop.call_soon_threadsafe(self._handle_disconnect, reason_code)

    def _on_message(self, client, userdata, msg: mqtt.MQTTMessage) -> None:
        prefix = f"{self._base}/{TOPIC_VALUE}/"
        if not msg.topic.startswith(prefix) or not msg.payload:
            return
        try:
            payload = json.loads(msg.payload)
        except ValueError:
            _LOGGER.debug("Unlesbare Nachricht auf %s", msg.topic)
            return
        if not isinstance(payload, dict):
            payload = {"v": payload}
        self.hass.loop.call_soon_threadsafe(
            self._handle_value, msg.topic[len(prefix) :], payload
        )

    # --------------------------------------------- ab hier: Ereignisschleife
    @callback
    def _handle_connect(self, reason_code) -> None:
        if not reason_code.is_failure:
            self._auth_failures = 0
            self.connected = True
            self.last_error = None
            if self._client is not None and self._late:
                self._client.subscribe([(self.topic_value(t), 0) for t in self._late])
            self._late.clear()
            if self.on_connected:
                self.on_connected()
        else:
            self.connected = False
            self.last_error = str(reason_code)
            _LOGGER.warning("Portal lehnt die Verbindung ab: %s", reason_code)
            if reason_code.value in AUTH_CODES:
                self._auth_failures += 1
                first = not self._first_result.is_set()
                if first or self._auth_failures >= MAX_AUTH_FAILURES:
                    # Nicht endlos weiter anmelden, sonst droht eine Sperre.
                    self.auth_failed = True
                    if not first:
                        self.hass.async_create_task(self.async_disconnect())
                        if self.on_auth_failed:
                            self.on_auth_failed()
        self._first_result.set()
        self._notify(CONNECTION)

    @callback
    def _handle_disconnect(self, reason_code) -> None:
        if self.connected:
            _LOGGER.info("Verbindung zum Portal getrennt: %s", reason_code)
        self.connected = False
        self._notify(CONNECTION)

    @callback
    def _handle_value(self, topic_id: str, payload: dict[str, Any]) -> None:
        # "createdAt" kennzeichnet Antworten aus dem Speicher des Portals. Nach
        # dem Schreiben enthalten sie noch eine Weile den alten Wert.
        stored = "createdAt" in payload
        if "v" not in payload and "h" in payload and "min" in payload:
            # Uhrzeit des PoolManager: {"h":8,"min":30,"s":0,"use_seconds":false}
            payload = {**payload, "v": clock_text(payload)}
        if self._probe is not None and self._probe[0] == topic_id:
            self._probe[1].set()
        if topic_id == TOPIC_CHANGE and not stored:
            self._handle_change(payload)
        if (pending := self._pending.get(topic_id)) is not None:
            if not _same(payload.get("v"), pending.value):
                # Alter Stand oder Zwischenschritt: merken, aber nicht anzeigen
                if not stored:
                    pending.actual = payload
                    pending.confirmed = False
                return
            if (
                stored
                and pending.superseded
                and not pending.confirmed
                and pending.checks < 2
            ):
                # Passt nur zufaellig: Stand von vor den schnellen Befehlen
                return
            self._finish_write(topic_id)
        is_new = topic_id not in self._data
        self._data[topic_id] = payload
        if is_new and self.on_new_id:
            self.on_new_id(topic_id)
        self._notify(topic_id)

    @callback
    def _handle_change(self, change: dict[str, Any]) -> None:
        """Uebernimmt einen geaenderten Wert aus dem Aenderungsprotokoll."""
        topic_id, new = str(change.get("id")), change.get("new")
        current = self._data.get(topic_id)
        if new is None or current is None or "v" not in current:
            return
        if isinstance(current["v"], (int, float)):
            # Das Protokoll nennt auch Zahlen als Text
            # und je nach Firmware skaliert. Nur Rohwerte uebernehmen.
            try:
                new = float(new)
            except (TypeError, ValueError):
                return
            if not new.is_integer() and isinstance(current["v"], int):
                return
            new = int(new) if new.is_integer() else new
        else:
            new = str(new)
            # Aeltere Firmware nennt nur die Nummer: 54 statt 19.54
            if str(current["v"]).startswith("19.") and new.isdigit():
                new = f"19.{new}"
        if (pending := self._pending.get(topic_id)) is not None:
            pending.actual = {**current, "v": new}
            pending.confirmed = _same(new, pending.value)
            return
        self._data[topic_id] = {**current, "v": new}
        self._notify(topic_id)

    @callback
    def _finish_write(self, topic_id: str) -> None:
        pending = self._pending.pop(topic_id, None)
        if pending is not None and pending.cancel is not None:
            pending.cancel()

    @callback
    def _schedule_check(self, topic_id: str, pending: PendingWrite) -> None:
        """Fragt einen geschriebenen Wert nach, bis er bestaetigt ist."""
        elapsed = WRITE_CHECKS[pending.checks - 1] if pending.checks else 0
        last = pending.checks == len(WRITE_CHECKS) - 1
        delay = WRITE_CHECKS[pending.checks] - elapsed

        async def _check(_now: Any) -> None:
            pending.cancel = None
            if last:
                self._pending.pop(topic_id, None)
                if not pending.confirmed:
                    _LOGGER.warning(
                        "Das Geraet hat %s = %s nicht bestaetigt",
                        topic_id,
                        pending.value,
                    )
                    if pending.actual is not None:
                        self._data[topic_id] = pending.actual
                        self._notify(topic_id)
            else:
                pending.checks += 1
                self._schedule_check(topic_id, pending)
            if self.connected and not pending.confirmed:
                await self._publish(TOPIC_GET, topic_id, None)

        pending.cancel = async_call_later(self.hass, delay, _check)

    @callback
    def _notify(self, topic_id: str) -> None:
        keys = list(self._listeners) if topic_id == CONNECTION else [topic_id]
        for key in keys:
            for listener in list(self._listeners.get(key, ())):
                listener()

    @callback
    def add_listener(
        self, topic_id: str, listener: Callable[[], None]
    ) -> Callable[[], None]:
        """Meldet einen Zuhoerer an, Rueckgabe meldet ihn wieder ab."""
        if topic_id != CONNECTION:
            self.watch((topic_id,))
        self._listeners.setdefault(topic_id, []).append(listener)

        @callback
        def _remove() -> None:
            self._listeners[topic_id].remove(listener)

        return _remove

    @callback
    def watch(self, topic_ids: Iterable[str]) -> None:
        """Abonniert weitere Themen dauerhaft."""
        for topic_id in topic_ids:
            if topic_id in self._topics:
                continue
            self._topics.add(topic_id)
            if self._client is not None and self.connected:
                self._client.subscribe(self.topic_value(topic_id), qos=0)
            elif self._client is not None:
                self._late.add(topic_id)

    @property
    def watched(self) -> set[str]:
        """Alle dauerhaft abonnierten Themen."""
        return set(self._topics)

    def payload(self, topic_id: str) -> dict[str, Any] | None:
        """Letzte Nachricht eines Datenpunkts."""
        return self._data.get(topic_id)

    @property
    def known_ids(self) -> set[str]:
        """Alle bisher gesehenen Datenpunkte."""
        return set(self._data)

    # ------------------------------------------------------------- Aktionen
    async def _publish(self, kind: str, topic_id: str, payload: str | None) -> None:
        if (client := self._client) is None or not self.connected:
            raise HomeAssistantError(
                translation_domain=DOMAIN, translation_key="not_connected"
            )
        # Reiht nur ein, gesendet wird im Netzwerkthread. Blockiert also nicht.
        client.publish(f"{self._base}/{kind}/{topic_id}", payload, 0, False)

    async def async_set(
        self,
        topic_id: str,
        value: int | str | list[int],
        body: dict[str, Any] | None = None,
    ) -> None:
        """Setzt einen Rohwert und zeigt ihn sofort an.

        Die Firmware ignoriert Nutzlasten mit Leerzeichen. Codes wie 19.100
        muessen als Zeichenkette gesendet werden, sonst wird daraus 19.1.
        Bleibt die Bestaetigung aus, kommt der vorherige Wert zurueck.
        """
        # "body" ersetzt "v", wenn das Geraet ein eigenes Format erwartet
        payload = json.dumps(
            {"t": topic_id, **({"v": value} if body is None else body)},
            separators=(",", ":"),
            ensure_ascii=False,
        )
        self.watch((topic_id,))
        await self._publish(TOPIC_SET, topic_id, payload)
        await self._publish(TOPIC_GET, topic_id, None)
        self._last_write = self.hass.loop.time()
        earlier = self._pending.get(topic_id)
        current = self._data.get(topic_id)
        # Bei schneller Folge zaehlt der letzte gemeldete Stand
        actual = earlier.actual if earlier else current
        self._finish_write(topic_id)
        self._pending[topic_id] = pending = PendingWrite(
            value, actual, superseded=earlier is not None
        )
        self._schedule_check(topic_id, pending)
        if current is not None:
            self._data[topic_id] = {**current, "v": value}
            self._notify(topic_id)

    async def async_prime(self, topic_ids: Iterable[str], rate: float) -> bool:
        """Fragt Werte gedrosselt ab. True, wenn alle angefragt wurden."""
        for topic_id in topic_ids:
            try:
                await self._publish(TOPIC_GET, topic_id, None)
            except HomeAssistantError:
                return False
            await asyncio.sleep(1 / rate)
        return True

    async def async_scan(
        self,
        topic_ids: list[str],
        rate: float,
        on_block: Callable[[list[str]], None] | None = None,
    ) -> bool:
        """Sucht in kleinen Bloecken nach weiteren Datenpunkten.

        Nach jedem Block wartet die Suche, bis das Portal nachgekommen ist, und
        nach einem Schreibbefehl macht sie Pause. So staut sich nichts vor den
        Befehlen des Nutzers.
        """
        for start in range(0, len(topic_ids), SCAN_BLOCK):
            while (
                self._last_write is not None
                and (rest := self._last_write + SCAN_PAUSE - self.hass.loop.time()) > 0
            ):
                await asyncio.sleep(rest)
            block = topic_ids[start : start + SCAN_BLOCK]
            if self._client is None or not self.connected:
                return False
            self._client.subscribe([(self.topic_value(t), 0) for t in block])
            await asyncio.sleep(1)
            try:
                if not await self.async_prime(block, rate) or not await self._settle():
                    return False
            finally:
                extra = [self.topic_value(t) for t in block if t not in self._topics]
                if extra and self._client is not None and self.connected:
                    self._client.unsubscribe(extra)
            if on_block:
                on_block(block)
        return True

    async def _settle(self) -> bool:
        """Fragt einen bekannten Wert ab und wartet auf dessen Antwort."""
        topic_id = next(
            (t for t in sorted(self._topics) if "createdAt" in self._data.get(t, {})),
            None,
        )
        if topic_id is None:
            await asyncio.sleep(2)
            return self.connected
        self._probe = (topic_id, asyncio.Event())
        try:
            await self._publish(TOPIC_GET, topic_id, None)
            async with asyncio.timeout(SCAN_PROBE_TIMEOUT):
                await self._probe[1].wait()
        except HomeAssistantError:
            return False
        except TimeoutError:
            pass
        finally:
            self._probe = None
        return True
