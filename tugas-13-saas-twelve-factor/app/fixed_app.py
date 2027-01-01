"""
Tugas 13 - Versi Perbaikan Aplikasi Setelah Audit Twelve-Factor App

Perbaikan utama:
- Factor I (Codebase): tetap dalam satu repository Git yang sama dengan konfigurasi terpisah per environment.
- Factor II (Dependencies): dependensi dideklarasikan eksplisit di app/requirements.txt dengan versi terkunci.
- Factor III (Config): kredensial, endpoint, dan path log dibaca dari environment variable (dengan fallback aman untuk lokal).
"""

from datetime import datetime, timezone
import os
from pathlib import Path
import requests


def get_config():
    database_url = os.getenv("DATABASE_URL")
    payment_api_key = os.getenv("PAYMENT_API_KEY")
    payment_notify_url = os.getenv(
        "PAYMENT_NOTIFY_URL",
        "https://api.paymentgateway.example.com/v1/notify",
    )
    default_log_path = str(Path(__file__).resolve().parent / "logs" / "app.log")
    log_path = os.getenv("LOG_PATH", default_log_path)
    app_env = os.getenv("APP_ENV", "development")

    return {
        "app_env": app_env,
        "database_url": database_url,
        "payment_api_key": payment_api_key,
        "payment_notify_url": payment_notify_url,
        "log_path": log_path,
    }


def kirim_notifikasi_pembayaran(user_id, jumlah, config=None):
    """Kirim notifikasi ke payment gateway eksternal menggunakan config dari env var."""
    cfg = config or get_config()
    api_key = cfg["payment_api_key"]
    if not api_key:
        raise ValueError("PAYMENT_API_KEY belum diatur di environment variable.")

    response = requests.post(
        cfg["payment_notify_url"],
        headers={"Authorization": f"Bearer {api_key}"},
        json={"user_id": user_id, "jumlah": jumlah},
        timeout=10,
    )
    return response.status_code


def catat_log(pesan, log_path=None):
    target_path = Path(log_path or get_config()["log_path"])
    target_path.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    with target_path.open("a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {pesan}\n")


if __name__ == "__main__":
    cfg = get_config()
    db_status = "terkonfigurasi" if cfg["database_url"] else "belum diatur (set DATABASE_URL)"
    key_status = "terkonfigurasi" if cfg["payment_api_key"] else "belum diatur (set PAYMENT_API_KEY)"

    print(f"Environment : {cfg['app_env']}")
    print(f"Database    : {db_status}")
    print(f"API Key     : {key_status}")
    print(f"Log Path    : {cfg['log_path']}")
    catat_log("Aplikasi dimulai (fixed_app.py)")