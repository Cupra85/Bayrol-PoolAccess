"""Konstanten der Integration Bayrol PoolAccess."""
from __future__ import annotations

from typing import Final

DOMAIN: Final = "bayrol_poolaccess"

# --- Zugang -----------------------------------------------------------------
API_HOST: Final = "www.bayrol-poolaccess.de"
API_URL: Final = f"https://{API_HOST}/api/"
MQTT_HOST: Final = API_HOST
MQTT_PORT: Final = 8083          # WebSocket-Port der Web-Clients
MQTT_PATH: Final = "/mqtt"      # Vorgabewert von paho, auch bei der Community-Integration
MQTT_PASSWORD: Final = "*"      # wie der Web-Client; massgeblich ist das Token
MQTT_KEEPALIVE: Final = 60

# Port 8883 ist der ausgehende Port des Geraets zum Portal, nicht der Clientport.

# --- Konfigurationsschluessel ------------------------------------------------
CONF_APP_LINK_CODE: Final = "app_link_code"
CONF_MODEL: Final = "model"
CONF_SERIAL: Final = "serial"
CONF_TOKEN: Final = "access_token"

CONF_ENABLE_WRITE: Final = "enable_write"
CONF_HELP_ATTRIBUTE: Final = "help_attribute"
CONF_ALL_DATAPOINTS: Final = "all_datapoints"
CONF_REDISCOVER: Final = "rediscover"

DEFAULT_ENABLE_WRITE: Final = False
DEFAULT_HELP_ATTRIBUTE: Final = True
DEFAULT_ALL_DATAPOINTS: Final = False

# --- Geraetemodelle ----------------------------------------------------------
MODEL_AUTOMATIC_SALT: Final = "automatic_salt"
MODEL_AUTOMATIC_CLPH: Final = "automatic_clph"
MODEL_PM5: Final = "pm5"

MODELS: Final = {
    MODEL_AUTOMATIC_SALT: "Automatic SALT",
    MODEL_AUTOMATIC_CLPH: "Automatic Cl-pH",
    MODEL_PM5: "PoolManager 5",
}

# Datendatei und Variantenfilter je Modell
MODEL_DATA: Final = {
    MODEL_AUTOMATIC_SALT: ("automatic", "salt"),
    MODEL_AUTOMATIC_CLPH: ("automatic", "cl-ph"),
    MODEL_PM5: ("pm5", None),
}

# --- MQTT-Themen -------------------------------------------------------------
TOPIC_PREFIX: Final = "d02"
TOPIC_VALUE: Final = "v"      # Wert vom Geraet
TOPIC_GET: Final = "g"        # Wert anfordern
TOPIC_SET: Final = "s"        # Wert setzen (Format nicht verifiziert)

TOPIC_STATUS: Final = "1"     # Geraetestatus, 17.0 = offline
TOPIC_MESSAGE: Final = "9"    # wichtigste aktuelle Meldung
TOPIC_MESSAGE_LIST: Final = "10"

# --- Abstimmung --------------------------------------------------------------
CONNECT_TIMEOUT: Final = 30
PRIME_RATE: Final = 2.0              # Anfragen je Sekunde
REFRESH_MIN_INTERVAL: Final = 900    # fruehestens alle 15 min erneut abfragen
RECONNECT_MIN: Final = 10
RECONNECT_MAX: Final = 600
MAX_AUTH_FAILURES: Final = 3
STORAGE_VERSION: Final = 1

SIGNAL_UPDATE: Final = DOMAIN + "_update_{}"

PLATFORMS: Final = ["sensor", "binary_sensor", "number", "select", "switch"]

LANGUAGES: Final = ["de", "en", "fr", "es", "it", "pl"]
