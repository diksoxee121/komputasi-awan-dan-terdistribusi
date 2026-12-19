# Jurnal Proses — Tugas 12

## Konfigurasi di Dashboard Platform PaaS
- **Platform**: Render (`Free` Web Service) terhubung ke repository GitHub `diksoxee121/komputasi-awan-dan-terdistribusi`.
- **Langkah konfigurasi**:
  1. Membuat **New Web Service** dan memilih repository GitHub proyek.
  2. Mengatur **Root Directory** ke `tugas-12-implementasi-iaas/app` (sesuaikan bila berbeda).
  3. Mengatur **Build Command** menjadi `pip install -r requirements.txt` dan **Start Command** menjadi `gunicorn app:app` (serta memilih paket `Free`).
  4. Menjalankan **Create Web Service** dan memantau log *build* hingga status berubah menjadi **Live**.
- **Screenshot langkah penting di `bukti/`**:
  - `bukti/01_render_config_dan_build.png`: konfigurasi service dan proses build.
  - `bukti/02_render_live_service.png`: status service aktif (`Live`) dan URL publik.
  - `bukti/03_browser_home_dan_health.png`: hasil akses aplikasi di browser.

## Kendala saat build/run & deploy
- Catat di sini jika ada kendala saat uji lokal maupun saat *build*/*deploy* di Render (misalnya salah *Root Directory*, paket belum masuk ke `requirements.txt`, atau jeda *cold start* saat pertama kali membuka URL *free tier*) beserta cara mengatasinya.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-09 | Gemini | Memberikan instruksi Tugas 12 (Implementasi PaaS) dan kerangka pengerjaan | Menyarankan penggunaan Flask + Gunicorn di Render free tier, langkah uji lokal, struktur `bukti/`, serta kerangka analisis tanggung jawab PaaS vs IaaS | Membuat/menyesuaikan `app/app.py` dan `app/requirements.txt`, menguji secara lokal, melakukan deploy di Render, mengambil screenshot bukti, dan menyusun `README.md` serta `JURNAL.md` |