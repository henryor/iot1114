
import ssl
import json
import threading
import paho.mqtt.client as mqtt

def init_mqtt(app, socketio):
    cfg = app.config
    client = mqtt.Client(client_id=cfg["MQTT_CLIENT_ID"], clean_session=True)

    if cfg["MQTT_USERNAME"]:
        client.username_pw_set(cfg["MQTT_USERNAME"], cfg["MQTT_PASSWORD"])

    if cfg["MQTT_TLS"]:
        client.tls_set(cert_reqs=ssl.CERT_REQUIRED)
        client.tls_insecure_set(False)

    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            app.logger.info("MQTT conectado")
            client.subscribe(cfg["MQTT_TOPIC"])
        else:
            app.logger.error(f"Error MQTT connect rc={rc}")

    def on_message(client, userdata, msg):
        try:
            payload = msg.payload.decode("utf-8", errors="ignore")
            data = json.loads(payload)
        except Exception:
            app.logger.warning("Mensaje MQTT no es JSON, envolviendo como texto")
            data = {"raw": payload, "topic": msg.topic}

        # Emitir a Socket.IO
        socketio.emit("sensor_data", data, namespace="/stream")

    client.on_connect = on_connect
    client.on_message = on_message

    def _loop():
        app.logger.info(f"Conectando a MQTT {cfg['MQTT_BROKER_HOST']}:{cfg['MQTT_BROKER_PORT']} topic={cfg['MQTT_TOPIC']}")
        client.connect(cfg["MQTT_BROKER_HOST"], cfg["MQTT_BROKER_PORT"], keepalive=60)
        client.loop_forever()

    t = threading.Thread(target=_loop, daemon=True)
    t.start()
