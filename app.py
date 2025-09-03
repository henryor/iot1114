
from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO
from config import Config
import json

socketio = None  # Inicializado en create_app

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    global socketio
    socketio = SocketIO(app, cors_allowed_origins="*")

    # Rutas
    @app.get("/")
    def index():
        return render_template("index.html")

    @app.post("/api/ingest")
    def ingest():
        # Seguridad por token simple
        from flask import current_app
        token_cfg = current_app.config.get("INGEST_TOKEN")
        token_hdr = request.headers.get("x-ingest-token") or request.headers.get("X-Ingest-Token")
        if token_cfg and token_hdr != token_cfg:
            return jsonify({"ok": False, "error": "unauthorized"}), 401
        try:
            data = request.get_json(force=True)
            # Validación mínima
            if not isinstance(data, dict) or "value" not in data:
                return jsonify({"ok": False, "error": "invalid payload"}), 400
            # Emite a todos los clientes conectados
            socketio.emit("sensor_data", data, namespace="/stream")
            return jsonify({"ok": True})
        except Exception as e:
            return jsonify({"ok": False, "error": str(e)}), 400

    # MQTT (opcional)
    if app.config["MQTT_ENABLED"]:
        from mqtt_client import init_mqtt
        init_mqtt(app, socketio)

    return app

if __name__ == "__main__":
    app = create_app()
    # eventlet permite websockets en dev de forma sencilla
    socketio.run(app, host="0.0.0.0", port=5000)
