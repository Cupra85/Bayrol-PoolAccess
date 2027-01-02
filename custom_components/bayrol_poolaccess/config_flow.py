"""Einrichtungsdialog der Integration Bayrol PoolAccess."""
from __future__ import annotations

import logging
from collections.abc import Mapping
from typing import Any

import voluptuous as vol

from homeassistant.config_entries import (
    SOURCE_RECONFIGURE,
    ConfigEntry,
    ConfigFlow,
    ConfigFlowResult,
    OptionsFlow,
)
from homeassistant.core import callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import (
    BooleanSelector,
    SelectOptionDict,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
    TextSelector,
)

from . import discovery_store
from .api import BayrolAuthError, BayrolConnectionError, async_resolve_link_code
from .const import (
    AUTOMATIC_MODELS,
    CONF_APP_LINK_CODE,
    CONF_APPLY_DEFAULTS,
    CONF_BOX,
    CONF_ENABLE_WRITE,
    CONF_EXTRA,
    CONF_HELP_ATTRIBUTE,
    CONF_MODEL,
    CONF_REDISCOVER,
    CONF_SERIAL,
    CONF_TOKEN,
    DEFAULT_BOX,
    DEFAULT_EXTRA,
    DEFAULT_ENABLE_WRITE,
    DEFAULT_HELP_ATTRIBUTE,
    DOMAIN,
    MODELS,
)

_LOGGER = logging.getLogger(__name__)

MODEL_OPTIONS = [
    SelectOptionDict(value=key, label=label) for key, label in MODELS.items()
]

MODEL_SELECTOR = SelectSelector(
    SelectSelectorConfig(options=MODEL_OPTIONS, mode=SelectSelectorMode.LIST)
)
WITH_BOX, WITHOUT_BOX = "with_box", "without_box"
BOX_SELECTOR = SelectSelector(
    SelectSelectorConfig(
        options=[WITH_BOX, WITHOUT_BOX],
        mode=SelectSelectorMode.LIST,
        translation_key=CONF_BOX,
    )
)

STEP_USER = vol.Schema(
    {
        vol.Required(CONF_APP_LINK_CODE): TextSelector(),
        vol.Required(CONF_MODEL): MODEL_SELECTOR,
    }
)

STEP_REAUTH = vol.Schema({vol.Required(CONF_APP_LINK_CODE): TextSelector()})


class BayrolConfigFlow(ConfigFlow, domain=DOMAIN):
    """Fuehrt durch die Einrichtung."""

    VERSION = 1
    MINOR_VERSION = 3

    def __init__(self) -> None:
        self._reauth_entry: ConfigEntry | None = None
        # Angaben aus dem ersten Schritt
        self._data: dict[str, Any] = {}

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            session = async_get_clientsession(self.hass)
            try:
                token, serial = await async_resolve_link_code(
                    session, user_input[CONF_APP_LINK_CODE]
                )
            except BayrolAuthError:
                errors["base"] = "invalid_auth"
            except BayrolConnectionError:
                errors["base"] = "cannot_connect"
            except Exception:
                _LOGGER.exception("Unerwarteter Fehler bei der Anmeldung")
                errors["base"] = "unknown"
            else:
                await self.async_set_unique_id(serial)
                if self._reauth_entry:
                    self._abort_if_unique_id_mismatch(reason="wrong_device")
                    return self.async_update_reload_and_abort(
                        self._reauth_entry,
                        data={
                            **self._reauth_entry.data,
                            CONF_APP_LINK_CODE: user_input[CONF_APP_LINK_CODE],
                            CONF_TOKEN: token,
                            CONF_SERIAL: serial,
                        },
                    )
                self._abort_if_unique_id_configured()
                self._data = {
                    CONF_APP_LINK_CODE: user_input[CONF_APP_LINK_CODE],
                    CONF_MODEL: user_input[CONF_MODEL],
                    CONF_SERIAL: serial,
                    CONF_TOKEN: token,
                }
                return await self._async_model_chosen()

        return self.async_show_form(
            step_id="user",
            data_schema=STEP_REAUTH if self._reauth_entry else STEP_USER,
            errors=errors,
        )

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Modell einer vorhandenen Anlage aendern."""
        entry = self._get_reconfigure_entry()
        if user_input is not None:
            self._data = {**entry.data, CONF_MODEL: user_input[CONF_MODEL]}
            return await self._async_model_chosen()
        return self.async_show_form(
            step_id="reconfigure",
            data_schema=vol.Schema(
                {
                    vol.Required(
                        CONF_MODEL, default=entry.data[CONF_MODEL]
                    ): MODEL_SELECTOR
                }
            ),
        )

    async def _async_model_chosen(self) -> ConfigFlowResult:
        """Nur der Automatic kennt die Smart-&-Easy-Box."""
        if self._data[CONF_MODEL] in AUTOMATIC_MODELS:
            return await self.async_step_box()
        self._data.pop(CONF_BOX, None)
        return await self._async_finish()

    async def async_step_box(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Mit oder ohne Smart-&-Easy-Box."""
        if user_input is not None:
            self._data[CONF_BOX] = user_input[CONF_BOX] == WITH_BOX
            return await self._async_finish()
        key = vol.Required(CONF_BOX)
        if self.source == SOURCE_RECONFIGURE:
            box = self._data.get(CONF_BOX, DEFAULT_BOX)
            key = vol.Required(CONF_BOX, default=WITH_BOX if box else WITHOUT_BOX)
        return self.async_show_form(
            step_id="box",
            data_schema=vol.Schema({key: BOX_SELECTOR}),
            description_placeholders={"model": MODELS[self._data[CONF_MODEL]]},
        )

    async def _async_finish(self) -> ConfigFlowResult:
        """Eintrag anlegen oder aendern."""
        model = self._data[CONF_MODEL]
        title = f"{MODELS[model]} {self._data[CONF_SERIAL]}"
        # Beim naechsten Laden gelten die Voreinstellungen dieser Auswahl
        data = {**self._data, CONF_APPLY_DEFAULTS: True}
        if self.source != SOURCE_RECONFIGURE:
            return self.async_create_entry(title=title, data=data)

        entry = self._get_reconfigure_entry()
        old = entry.data[CONF_MODEL]
        if model != old:
            # Das andere Modell hat weitere Datenpunkte: neu suchen
            runtime = getattr(entry, "runtime_data", None)
            if runtime is not None and runtime.forget:
                runtime.forget()
            await discovery_store(self.hass, entry.entry_id).async_remove()
        own_title = entry.title != f"{MODELS[old]} {entry.data[CONF_SERIAL]}"
        return self.async_update_reload_and_abort(
            entry, title=entry.title if own_title else title, data=data
        )

    async def async_step_reauth(
        self, entry_data: Mapping[str, Any]
    ) -> ConfigFlowResult:
        self._reauth_entry = self.hass.config_entries.async_get_entry(
            self.context["entry_id"]
        )
        return await self.async_step_user()

    @staticmethod
    @callback
    def async_get_options_flow(entry: ConfigEntry) -> OptionsFlow:
        return BayrolOptionsFlow()


class BayrolOptionsFlow(OptionsFlow):
    """Einstellungen nach der Einrichtung."""

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        options = self.config_entry.options
        if user_input is not None:
            if user_input.pop(CONF_REDISCOVER, False):
                entry_id = self.config_entry.entry_id
                # Sonst schreibt der laufende Eintrag den alten Stand zurueck
                data = getattr(self.config_entry, "runtime_data", None)
                if data is not None and data.forget:
                    data.forget()
                await discovery_store(self.hass, entry_id).async_remove()
                if user_input == dict(options):  # sonst laedt der Zuhoerer neu
                    self.hass.config_entries.async_schedule_reload(entry_id)
            return self.async_create_entry(data=user_input)

        schema = vol.Schema(
            {
                vol.Optional(
                    CONF_ENABLE_WRITE,
                    default=options.get(CONF_ENABLE_WRITE, DEFAULT_ENABLE_WRITE),
                ): BooleanSelector(),
                vol.Optional(
                    CONF_EXTRA,
                    default=options.get(CONF_EXTRA, DEFAULT_EXTRA),
                ): BooleanSelector(),
                vol.Optional(
                    CONF_HELP_ATTRIBUTE,
                    default=options.get(CONF_HELP_ATTRIBUTE, DEFAULT_HELP_ATTRIBUTE),
                ): BooleanSelector(),
                vol.Optional(CONF_REDISCOVER, default=False): BooleanSelector(),
            }
        )
        return self.async_show_form(step_id="init", data_schema=schema)
