"""Standard-Entitaeten je Modell: feste IDs und feste Zustandstexte.

Diese Entitaeten gibt es immer. Alle uebrigen Datenpunkte der Firmwaretabelle
kommen mit der Option "Weitere Datenpunkte" hinzu (Voreinstellung: an).

Felder, die hier fehlen (Einheit, Faktor, Grenzen), stehen in der Tabelle.
"source" nennt das Thema, wenn mehrere Entitaeten dasselbe nutzen.
"""
from __future__ import annotations

from typing import Any, Final

from .const import MODEL_AUTOMATIC_CLPH, MODEL_AUTOMATIC_SALT, MODEL_PM5

YES, NO = "19.17", "19.18"


def _sensor(key: str, **extra: Any) -> dict[str, Any]:
    return {"platform": "sensor", "key": key, "kind": "zahl", **extra}


def _state(key: str, texts: dict[str, str], platform: str = "sensor") -> dict[str, Any]:
    return {
        "platform": platform,
        "key": key,
        "kind": "auswahl",
        "texts": texts,
        "options": list(texts),
    }


def _number(key: str, **extra: Any) -> dict[str, Any]:
    return {
        "platform": "number",
        "key": key,
        "kind": "zahl",
        "device_class": None,
        **extra,
    }


def _steps(key: str, first: float, last: float) -> dict[str, Any]:
    return {"platform": "select", "key": key, "kind": "stufen", "steps": (first, last)}


def _switch(key: str) -> dict[str, Any]:
    return {"platform": "switch", "key": key, "kind": "auswahl", "on": YES, "off": NO}


def _contact(key: str, device_class: str, on: str | None, off: str) -> dict[str, Any]:
    return {
        "platform": "binary_sensor",
        "key": key,
        "kind": "kontakt",
        "device_class": device_class,
        "on": on,
        "off": off,
    }


# --- Filterpumpe des Automatic -----------------------------------------------
FLAG_TEMPERATURE: Final = "11.7"
FLAG_NO_TEMPERATURE: Final = "11.71"
FLAG_VARIABLE_PUMP: Final = "11.74"
FLAGS_PUMP_OUTPUT: Final = ("11.91", "11.92", "11.93", "11.94")

# (variable Drehzahl, Temperaturfuehler) -> Datenpunkt
FILTRATION_TOPICS: Final = {
    (True, True): "5.184",
    (True, False): "5.271",
    (False, True): "5.256",
    (False, False): "5.272",
}
_SPEEDS = {"19.315": "Low", "19.316": "Med", "19.317": "High"}
_FIXED = {"19.313": "On"}
_AUTO = {"19.346": "Auto"}
_SMART = {"19.330": "Smart", "19.338": "Frost"}
_OFF = {"19.312": "Off"}
FILTRATION_MODES: Final = {
    "5.184": {**_SPEEDS, **_AUTO, **_SMART, **_OFF},
    "5.271": {**_SPEEDS, **_AUTO, **_OFF},
    "5.256": {**_FIXED, **_AUTO, **_SMART, **_OFF},
    "5.272": {**_FIXED, **_AUTO, **_OFF},
}

# --- Automatic ---------------------------------------------------------------
_CANISTER = {"19.257": "Missing", "19.258": "Not Empty", "19.259": "Empty"}
_OUTPUT = {"19.311": "Out - On", "19.100": "Out - Off", "19.345": "Out - Auto"}

_AUTOMATIC: dict[str, dict[str, Any]] = {
    "1": _contact("device_online", "connectivity", None, "17.0"),
    "4.182": _sensor("ph"),
    "4.82": _sensor("redox", device_class=None),
    "4.98": _sensor("temperature"),
    "4.4": _number("ph_alert_min", unit=None, device_class="ph"),
    "4.3": _number("ph_alert_max", unit=None, device_class="ph"),
    "4.27": _number("redox_alert_min", step=5),
    "4.26": _number("redox_alert_max", step=5),
    "4.28": _number("redox_target", step=5),
    "4.2": _number("ph_target", unit=None, device_class="ph"),
    "4.89": _sensor("ph_dosing_rate"),
    "5.98": _contact("flow_contact", "running", "19.177", "19.176"),
    "5.42": _switch("ph_dosing_on_off"),
    "5.80": _state("ph_minus_canister_status", _CANISTER),
    "messages": {
        "platform": "sensor",
        "key": "messages",
        "kind": "meldungstexte",
        "source": "10",
    },
    "message": {
        "platform": "event",
        "key": "message",
        "kind": "ereignis",
        "source": "10",
    },
    "5.186": _state("out_1_mode", _OUTPUT, "select"),
    "5.187": _state("out_2_mode", _OUTPUT, "select"),
    "5.188": _state("out_3_mode", _OUTPUT, "select"),
    "5.189": _state("out_4_mode", _OUTPUT, "select"),
    "filtration": {
        "platform": "select",
        "key": "filtration_mode",
        "kind": "filtration",
        "source": "5.184",
        "also": (
            "5.271",
            "5.256",
            "5.272",
            FLAG_TEMPERATURE,
            FLAG_NO_TEMPERATURE,
            FLAG_VARIABLE_PUMP,
            *FLAGS_PUMP_OUTPUT,
        ),
    },
}

# --- PoolManager 5 -----------------------------------------------------------
_PUMP = {"7001": "On", "7002": "Off"}
_FILL = {"7521": "Full", "7522": "Low", "7523": "Empty"}
_MODE = {"7002": "Off", "7007": "Auto"}

STANDARD: Final[dict[str, dict[str, dict[str, Any]]]] = {
    MODEL_AUTOMATIC_SALT: {
        **_AUTOMATIC,
        "4.100": _sensor("salt"),
        "4.144": _number("salt_preferred_level"),
        "4.91": _sensor("electrolyzer_production_rate"),
        "5.40": _switch("salt_electrolysis_on_off"),
    },
    MODEL_AUTOMATIC_CLPH: {
        **_AUTOMATIC,
        "4.90": _sensor("cl_dosing_rate"),
        "5.28": _contact("flow_in_230v", "running", "19.177", "19.176"),
        "5.154": _switch("cl_dosing_on_off"),
        "5.169": _state("cl_canister_status", _CANISTER),
    },
    MODEL_PM5: {
        "4.4001": _sensor("ph"),
        "4.4008": _sensor("cl"),
        "4.4033": _sensor("water_temperature"),
        "4.3001": _steps("ph_target", 6.2, 8.2),
        "4.3002": _steps("ph_alert_min", 5.7, 7.2),
        "4.3003": _steps("ph_alert_max", 7.2, 8.7),
        "4.3017": _steps("setpoint_chlorine", 0.1, 2.0),
        "4.3018": _steps("lower_alarm_threshold_chlorine", 0.1, 1.5),
        "4.3019": _steps("upper_alarm_threshold_chlorine", 0.4, 3.0),
        "5.5017": _state("ph_mode", _MODE, "select"),
        "5.5018": _state("cl_mode", _MODE, "select"),
        "5.5427": _state(
            "filter_pump_mode",
            {
                "7389": "Eco",
                "7390": "Normal",
                "7391": "High",
                "7392": "Auto",
                "7393": "Off",
            },
            "select",
        ),
        "5.6012": _state("ph_pump_status", _PUMP),
        "5.6013": _state("cl_pump_status", _PUMP),
        "5.6064": _state("ph_canister_level", _FILL),
        "5.6066": _state("cl_canister_level", _FILL),
        "5.6083": _state(
            "filter_pump_current_speed",
            {"7239": "Off", "7240": "Normal", "7241": "Eco", "7242": "High"},
        ),
    },
}

# --- Zuordnung auf der Geraeteseite ------------------------------------------
# Standardwerte ohne Eintrag stehen unter Steuerelemente oder Sensoren.
STANDARD_CATEGORY: Final = {
    "device_online": "diagnostic",
    "ph_alert_min": "config",
    "ph_alert_max": "config",
    "redox_alert_min": "config",
    "redox_alert_max": "config",
    "salt_preferred_level": "config",
    "lower_alarm_threshold_chlorine": "config",
    "upper_alarm_threshold_chlorine": "config",
}


def _ids(group: int, numbers: str) -> set[str]:
    """'1 5-7' -> {'4.1', '4.5', '4.6', '4.7'}"""
    found = set()
    for part in numbers.split():
        first, _, last = part.partition("-")
        found |= {f"{group}.{n}" for n in range(int(first), int(last or first) + 1)}
    return found


# Weitere Messwerte und Zustaende des Beckens. Alle uebrigen sind technische
# Hilfswerte und stehen unter Diagnose.
MAIN_SENSORS: Final = {
    "automatic": {"9", "10"}
    | _ids(4, "90 102 104-106 137 138 145-147 196 320-322 335 339 340 343")
    | _ids(5, "22 25 27-29 32 33 36-38 45 46 48 79 81 118 128 143 165-171")
    | _ids(5, "196-202 204 275"),
    "pm5": _ids(4, "4015 4022 4024 4027 4069 4071 4075 4106 4108 4109 4124 4129 4132")
    | _ids(5, "6014-6016 6028-6031 6039 6040 6058-6063 6065 6067-6072 6085 6086")
    | _ids(5, "6088 6089"),
}
# Weitere Sollwerte und Betriebsarten fuer den Alltag statt Konfiguration
MAIN_CONTROLS: Final = {
    # Sollwerte, Leistung und Lichtprogramme; Betriebsarten, BOOST, Pausen
    "automatic": _ids(4, "75 123 149 305-308")
    | _ids(5, "3 5 20 41 104-106 108 109 154 155 157 175 185 235-238"),
    "pm5": _ids(4, "3033 3049 3050 3118 3120 3376")
    | _ids(5, "5019-5021 5213 5224 5433-5436 5464 5485 5519 5553 5587 5621 5655"),
}


# Zahlen und Meldungen ueber das Geraet selbst statt ueber das Becken
TECHNICAL: Final = {
    # Versionen, Rechenwerte, Filterwert; Verbindung zur Steuerbox, Update
    "automatic": _ids(4, "44 67 68 173-175 197 319") | _ids(8, "37-39"),
    "pm5": _ids(8, "2034"),
}


# Weitere Werte, die beim Anlegen schon aktiv sind
DEFAULT_ON: Final = {
    # Software, Betriebsstunden der Zelle, Pumpenlaufzeit, Dosiermengen; Status,
    # Hinweise, Betriebsart und Betrieb der Elektrolyse, WLAN und Steuerbox
    "automatic": _ids(4, "109 120 321 339 343")
    | _ids(5, "22 25 27 29 41 45 46 81 153 167 171 242"),
    "pm5": set(),
}


def default_on(device_key: str, point: dict[str, Any]) -> bool:
    """Ob die Entitaet beim Anlegen aktiv ist."""
    return bool(point.get("standard")) or point["id"] in DEFAULT_ON[device_key]


def category(device_key: str, point: dict[str, Any]) -> str | None:
    """'config', 'diagnostic' oder None fuer Steuerelemente und Sensoren."""
    if point.get("standard"):
        return STANDARD_CATEGORY.get(point["key"])
    if point["id"] in TECHNICAL[device_key]:
        return "diagnostic"
    if point["platform"] == "binary_sensor":
        return None
    if point["platform"] == "sensor":
        return None if point["id"] in MAIN_SENSORS[device_key] else "diagnostic"
    return None if point["id"] in MAIN_CONTROLS[device_key] else "config"


# --- Meldungen des Automatic: Kennung fuer Automationen ------------------------
MESSAGE_KEYS: Final = {
    f"8.{number}": key
    for number, key in enumerate(
        (
            "al_no_flow_bnc",
            "al_no_flow_230V",
            "al_start_delay",
            "al_se_gas_detected",
            "al_se_err_setpoint_safe_mode",
            "al_se_err_setpoint_stopped",
            "al_se_err_setpoint",
            "al_se_err_rise_safe_mode",
            "al_se_err_rise_stopped",
            "al_se_err_rise",
            "al_ph_dosing_stopped",
            "al_mv_dosing_stopped",
            "al_ph_minus_empty",
            "al_ph_plus_empty",
            "al_salt_low_stopped",
            "al_salt_low_cell_protection",
            "al_salt_low_pre_warning",
            "al_se_production_low",
            "al_ph_too_high",
            "al_ph_too_low",
            "al_se_t_low_stopped",
            "al_se_t_low_stopped_user",
            "al_se_t_low_cell_protection",
            "al_mv_too_high",
            "al_mv_too_low",
            "al_se_no_current",
            "al_filtration_short",
            "al_cl_empty",
            "enjoy",
            "ev_sw_reset",
            "ev_system_start",
            "ev_default_reset",
            "al_fm_connection_lost",
            "al_fm_connection_unstable",
            "al_sw_update_required",
            "al_se_fault_one_polarity",
            "al_se_fault_voltage_ok",
            "al_se_fault_voltage_not_ok",
            "al_ph_dos_limit",
            "al_cl_dos_limit",
            "al_ph_out_of_range",
            "al_mv_out_of_range",
            "al_se_mv_out_of_range",
        ),
        start=5,
    )
}
# Alles andere ist eine Warnung
MESSAGE_KINDS: Final = {
    "8.7": "info",
    "8.33": "success",
    "8.35": "info",
    "8.36": "info",
}
