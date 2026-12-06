#!/bin/bash
# Tugas 11 - Script Otomasi Perusahaan (Skenario: Health Check Periodik)

set -euo pipefail

LOG_FILE="/opt/provision/provision.log"
APP_DIR="/opt/foodgo-service"
TARGET_URL="http://localhost:8000"

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

log "Provisioning dimulai - simulasi VM Linux kustom baru menyala"

# Siapkan direktori dan halaman status sederhana untuk target service internal
mkdir -p "$APP_DIR"
echo "FoodGo Internal Service OK" > "$APP_DIR/index.html"

# Jalankan service internal di background (simulasi aplikasi perusahaan di port 8000)
python3 -m http.server 8000 --directory "$APP_DIR" > /opt/provision/service.log 2>&1 &
SERVICE_PID=$!
sleep 2
log "Service internal dijalankan pada port 8000 (PID: $SERVICE_PID)"

# Loop monitoring health check setiap 5 detik
log "Memulai health check periodik ke $TARGET_URL setiap 5 detik..."
while true; do
    if curl -sf "$TARGET_URL" > /dev/null; then
        log "[OK] Service sehat (HTTP 200 di $TARGET_URL)"
    else
        log "[PERINGATAN] Service tidak merespons di $TARGET_URL!"
    fi
    sleep 5
done