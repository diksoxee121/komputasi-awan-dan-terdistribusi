from datetime import datetime, timezone
import os
from flask import Flask, jsonify

app = Flask(__name__)

GROUP_NAME = os.getenv("GROUP_NAME", "Kelompok FoodGo")
SERVICE_NAME = "foodgo-paas-web"


@app.route("/")
def home():
    server_time = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    return f"""
    <!doctype html>
    <html lang="id">
    <head>
      <meta charset="utf-8" />
      <title>FoodGo PaaS - Tugas 12</title>
    </head>
    <body style="font-family: Arial, sans-serif; max-width: 680px; margin: 40px auto; line-height: 1.6;">
      <h1>FoodGo Internal Web Service (PaaS)</h1>
      <p><strong>Kelompok:</strong> {GROUP_NAME}</p>
      <p><strong>Layanan:</strong> {SERVICE_NAME}</p>
      <p><strong>Waktu Server:</strong> {server_time}</p>
      <p><strong>Endpoint Health:</strong> <a href="/health">/health</a></p>
    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify(
        {
            "status": "ok",
            "service": SERVICE_NAME,
            "group": GROUP_NAME,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        }
    ), 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)