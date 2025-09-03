
# iot1114 — Flask + Wokwi Sensor Dashboard

Repositorio listo para subir a GitHub. Recibe datos de sensores desde Wokwi (ESP32/ESP8266) vía **MQTT** o **HTTP** y los muestra en tiempo real con **Flask-SocketIO** + **Chart.js**.

## 🚀 Inicio rápido
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python app.py
# http://127.0.0.1:5000
```

## ⚙️ Configuración MQTT
Edita `.env` (broker, topic). Ejemplo de topic por defecto: `wokwi/sensors/esp32`.

## 📡 Alternativa HTTP
```bash
curl -X POST http://127.0.0.1:5000/api/ingest \
  -H "Content-Type: application/json" \
  -d '{"device":"esp32-01","metric":"temperature","value":24.7,"unit":"C","ts":1699999999}'
```

## 🧪 Comandos Git para publicar
```bash
git init
git branch -M main
git add .
git commit -m "feat: inicializa iot1114 (Flask + MQTT + Socket.IO)"
git remote add origin <URL-DEL-REPO-EN-GITHUB>
git push -u origin main
```
> Si usas SSH: `git@github.com:TU_USUARIO/iot1114.git` — Si usas HTTPS: `https://github.com/TU_USUARIO/iot1114.git`

## 📦 Estructura
```
iot1114/
├─ app.py
├─ config.py
├─ mqtt_client.py
├─ requirements.txt
├─ .env.example
├─ templates/
├─ static/
└─ simulator/
```

---

**Desarrollado por via-tecno.com** (educativo/demo)


---
## 🚀 Despliegue en VPS (Nginx + systemd)

### Opción A) Manual por SSH
```bash
# en tu VPS (Ubuntu 22.04/24.04)
sudo apt update && sudo apt install -y nginx python3-venv git
git clone <tu-repo> /opt/iot1114
cd /opt/iot1114
cp .env.example .env  # ajusta INGEST_TOKEN, APP_DOMAIN, etc.
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# servicio
sudo cp deploy/iot1114.service /etc/systemd/system/iot1114.service
sudo systemctl daemon-reload
sudo systemctl enable iot1114.service
sudo systemctl start iot1114.service

# nginx
sudo cp deploy/iot1114.nginx /etc/nginx/sites-available/iot1114
sudo sed -i "s/___SERVER_NAME___/dashboard.ejemplo.com/g" /etc/nginx/sites-available/iot1114
sudo sed -i "s/___PORT___/5000/g" /etc/nginx/sites-available/iot1114
sudo ln -sf /etc/nginx/sites-available/iot1114 /etc/nginx/sites-enabled/iot1114
sudo nginx -t && sudo systemctl reload nginx
```

Para **HTTPS** con Let's Encrypt:
```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d dashboard.ejemplo.com
```

### Opción B) Automática con GitHub Actions
Configura los **Secrets** del repo:
- `VPS_HOST` (IP o dominio del VPS)
- `VPS_USER` (usuario SSH, ej. ubuntu)
- `VPS_SSH_KEY` (clave privada)
- `VPS_PATH` (ruta destino, ej. /opt/iot1114)
- `DOMAIN` (dominio público, ej. dashboard.kyrbot.com)

Al hacer `git push main`, se deploya automáticamente.
