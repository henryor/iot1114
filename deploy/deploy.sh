
#!/usr/bin/env bash
# deploy/deploy.sh — despliegue idempotente en VPS Ubuntu
# Requiere variables de entorno:
#   APP_ROOT (ruta destino), PYTHON (binario python), SERVICE_NAME (systemd), DOMAIN (para nginx), PORT (interno)

set -euo pipefail

APP_ROOT="${APP_ROOT:-/opt/iot1114}"
PYTHON="${PYTHON:-python3}"
SERVICE_NAME="${SERVICE_NAME:-iot1114}"
DOMAIN="${DOMAIN:-example.com}"
PORT="${PORT:-5000}"

echo "[1/5] Crear estructura en ${APP_ROOT}"
sudo mkdir -p "$APP_ROOT"
sudo chown -R "$USER":"$USER" "$APP_ROOT"

echo "[2/5] Sincronizar archivos"
rsync -av --delete --exclude '.git' ./ "$APP_ROOT/"

cd "$APP_ROOT"

echo "[3/5] Crear venv e instalar dependencias"
if [ ! -d ".venv" ]; then
  "$PYTHON" -m venv .venv
fi
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo "[4/5] Instalar servicio systemd"
sudo cp deploy/iot1114.service /etc/systemd/system/iot1114.service
sudo systemctl daemon-reload
sudo systemctl enable iot1114.service
sudo systemctl restart iot1114.service
sudo systemctl status iot1114.service --no-pager -l || true

echo "[5/5] Configurar Nginx (reverse proxy + websockets)"
sudo cp deploy/iot1114.nginx /etc/nginx/sites-available/iot1114
sudo sed -i "s/___SERVER_NAME___/${DOMAIN}/g" /etc/nginx/sites-available/iot1114
sudo sed -i "s/___PORT___/${PORT}/g" /etc/nginx/sites-available/iot1114
sudo ln -sf /etc/nginx/sites-available/iot1114 /etc/nginx/sites-enabled/iot1114
sudo nginx -t
sudo systemctl reload nginx

echo "✅ Despliegue terminado. https://${DOMAIN}"
