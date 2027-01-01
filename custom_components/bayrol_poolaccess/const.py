"""Konstanten der Integration Bayrol PoolAccess."""
from __future__ import annotations

from typing import Final

DOMAIN: Final = "bayrol_poolaccess"

# --- Zugang -----------------------------------------------------------------
API_HOST: Final = "www.bayrol-poolaccess.de"
API_URL: Final = f"https://{API_HOST}/api/"
MQTT_HOST: Final = API_HOST
MQTT_PORT: Final = 8083          # WebSocket-Port der Web-Clients
MQTT_PATH: Final = "/mqtt"
MQTT_PASSWORD: Final = "*"      # massgeblich ist das Token im Benutzernamen
MQTT_KEEPALIVE: Final = 60

# Port 8883 ist der ausgehende Port des Geraets zum Portal, nicht der Clientport.

# --- Konfigurationsschluessel ------------------------------------------------
CONF_APP_LINK_CODE: Final = "app_link_code"
CONF_MODEL: Final = "model"
CONF_BOX: Final = "smart_easy_box"
# Einmalig beim naechsten Laden: Entitaeten auf die Voreinstellung setzen
CONF_APPLY_DEFAULTS: Final = "apply_defaults"
CONF_SERIAL: Final = "serial"
CONF_TOKEN: Final = "access_token"

CONF_ENABLE_WRITE: Final = "enable_write"
CONF_HELP_ATTRIBUTE: Final = "help_attribute"
CONF_EXTRA: Final = "extra_datapoints"
CONF_REDISCOVER: Final = "rediscover"

DEFAULT_ENABLE_WRITE: Final = True
DEFAULT_HELP_ATTRIBUTE: Final = True
DEFAULT_EXTRA: Final = True
# Eintraege von vor 0.4.0 kennen die Auswahl nicht und behalten ihre Ausgaenge
DEFAULT_BOX: Final = True

# --- Geraetemodelle ----------------------------------------------------------
MODEL_AUTOMATIC_SALT: Final = "automatic_salt"
MODEL_AUTOMATIC_CLPH: Final = "automatic_clph"
MODEL_PM5: Final = "pm5"
MODEL_PM5_PRO: Final = "pm5_pro"
MODEL_ANALYT2: Final = "analyt2"
MODEL_ANALYT3: Final = "analyt3"

MODELS: Final = {
    MODEL_AUTOMATIC_SALT: "Automatic SALT",
    MODEL_AUTOMATIC_CLPH: "Automatic Cl-pH",
    MODEL_PM5: "PoolManager 5",
    MODEL_PM5_PRO: "PoolManager PRO",
    MODEL_ANALYT2: "Analyt 2",
    MODEL_ANALYT3: "Analyt 3",
}

AUTOMATIC_MODELS: Final = (MODEL_AUTOMATIC_SALT, MODEL_AUTOMATIC_CLPH)
# Modelle der PoolManager-5-Plattform: gleiche Firmware, gleiche Datenpunkt-
# Tabelle und Standard-Entitaeten wie der PM5.
PM5_MODELS: Final = (MODEL_PM5, MODEL_PM5_PRO, MODEL_ANALYT2, MODEL_ANALYT3)

# Datendatei je Modell
MODEL_DATA: Final = {
    MODEL_AUTOMATIC_SALT: "automatic",
    MODEL_AUTOMATIC_CLPH: "automatic",
    MODEL_PM5: "poolmanager",
    MODEL_PM5_PRO: "poolmanager",
    MODEL_ANALYT2: "poolmanager",
    MODEL_ANALYT3: "poolmanager",
}

# --- MQTT-Themen -------------------------------------------------------------
TOPIC_PREFIX: Final = "d02"
TOPIC_VALUE: Final = "v"      # Wert vom Geraet
TOPIC_GET: Final = "g"        # Wert anfordern
TOPIC_SET: Final = "s"        # Wert setzen

TOPIC_STATUS: Final = "1"     # Geraetestatus, 17.0 = offline
TOPIC_MESSAGE: Final = "9"    # wichtigste aktuelle Meldung
TOPIC_MESSAGE_LIST: Final = "10"
TOPIC_CHANGE: Final = "14"    # Aenderungsprotokoll mit altem und neuem Wert

# --- Abstimmung --------------------------------------------------------------
CONNECT_TIMEOUT: Final = 30
STANDARD_RATE: Final = 5.0           # Anfragen je Sekunde, Standardwerte
EXTRA_RATE: Final = 2.0              # Anfragen je Sekunde, weitere Datenpunkte
SCAN_START_DELAY: Final = 120        # Erstabfrage erst nach dem Start beginnen
SCAN_BLOCK: Final = 10               # Datenpunkte je Block der Erstabfrage
SCAN_PROBE_TIMEOUT: Final = 15       # so lange auf die Antwort zum Block warten
SCAN_PAUSE: Final = 60               # Ruhe nach einem Schreibbefehl
REFRESH_MIN_INTERVAL: Final = 900    # fruehestens alle 15 min erneut abfragen
RECONNECT_MIN: Final = 10
RECONNECT_MAX: Final = 120
MAX_AUTH_FAILURES: Final = 3
WRITE_CHECKS: Final = (20, 45, 90)   # Sekunden bis zur Rueckfrage nach dem Schreiben
STORAGE_VERSION: Final = 1

SIGNAL_UPDATE: Final = DOMAIN + "_update_{}"

PLATFORMS: Final = [
    "binary_sensor",
    "event",
    "number",
    "select",
    "sensor",
    "switch",
    "text",
    "time",
]

LANGUAGES: Final = ["de", "en", "fr", "es", "it", "pl"]
