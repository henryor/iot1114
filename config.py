
import os
from dotenv import load_dotenv

load_dotenv()  # Carga .env si existe

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")
    FLASK_DEBUG = os.getenv("FLASK_DEBUG", "false").lower() == "true"

    MQTT_ENABLED = os.getenv("MQTT_ENABLED", "true").lower() == "true"
    MQTT_BROKER_HOST = os.getenv("MQTT_BROKER_HOST", "localhost")
    MQTT_BROKER_PORT = int(os.getenv("MQTT_BROKER_PORT", "1883"))
    MQTT_USERNAME = os.getenv("MQTT_USERNAME", "") or None
    MQTT_PASSWORD = os.getenv("MQTT_PASSWORD", "") or None
    MQTT_TOPIC = os.getenv("MQTT_TOPIC", "wokwi/sensors/esp32")
    MQTT_CLIENT_ID = os.getenv("MQTT_CLIENT_ID", "flask-dashboard")
    MQTT_TLS = os.getenv("MQTT_TLS", "false").lower() == "true"


# Agregar a la Config
setattr(Config, "INGEST_TOKEN", os.getenv("INGEST_TOKEN", ""))
setattr(Config, "APP_DOMAIN", os.getenv("APP_DOMAIN", ""))
setattr(Config, "APP_ROOT", os.getenv("APP_ROOT", "/opt/iot1114"))
