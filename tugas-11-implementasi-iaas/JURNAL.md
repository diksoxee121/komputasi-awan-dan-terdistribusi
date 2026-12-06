# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- Skenario dipilih & alasan: **Health Check Periodik** (`http://localhost:8000`). Skenario ini dipilih karena mencerminkan tugas operasional harian sysadmin/DevOps pada server IaaS untuk memastikan layanan internal perusahaan tetap aktif, sekaligus mudah diuji secara deterministik dalam satu sesi container dengan cara mematikan proses layanan secara manual untuk memverifikasi munculnya log peringatan.

## Kendala saat build/run
- Saat `apt-get install` dijalankan di dalam `Dockerfile` berbasis `ubuntu:22.04`, proses build sempat menunggu/berisiko terhenti oleh dialog interaktif zona waktu (*tzdata*), sehingga ditambahkan `ENV DEBIAN_FRONTEND=noninteractive`.
- Selain itu, pada `provision.sh` diperlukan jeda singkat (`sleep 2`) setelah menjalankan `python3 -m http.server 8000 &` di latar belakang agar proses server siap menerima koneksi sebelum pengecekan `curl` pertama dijalankan.

## Percobaan Penghapusan Baris pada `provision.sh`
- **Baris yang dihapus**: `python3 -m http.server 8000 --directory "$APP_DIR" > /opt/provision/service.log 2>&1 &` (baris yang menyalakan service target pada port `8000`).
- **Hasil yang teramati**: Container tetap menyala dan loop `while true` berjalan setiap 5 detik, tetapi sejak pengecekan pertama `curl -sf http://localhost:8000` langsung gagal dan menulis `[PERINGATAN] Service tidak merespons di http://localhost:8000!` secara berulang karena tidak ada service yang mendengarkan pada port `8000`.
- **Kesimpulan eksperimen**: Tanpa inisialisasi service target pada tahap *provisioning*, mekanisme *health check* tetap bekerja akurat mendeteksi ketidaktersediaan layanan sejak awal VM dinyalakan.

## Bukti otomasi berjalan
- Ringkasan hasil (detail lengkap di folder `bukti/`):
  - Container berhasil di-build dari `ubuntu:22.04` dan menjalankan `provision.sh` otomatis saat `docker run`.
  - Log `bukti/health_check.log` mencatat `[OK] Service sehat (HTTP 200 di http://localhost:8000)` selama service berjalan, lalu langsung berubah mencatat `[PERINGATAN] Service tidak merespons di http://localhost:8000!` setelah proses `http.server` dimatikan via `docker exec`.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-06 | Gemini | Memberikan instruksi Tugas 11 (Implementasi IaaS) beserta template `Dockerfile`, `provision.sh`, `README.md`, dan `JURNAL.md` | Menyarankan skenario Health Check Periodik menggunakan `ubuntu:22.04`, `curl`, dan `python3 -m http.server` sebagai target uji, langkah verifikasi via `docker exec pkill`, serta kerangka analisis IaaS vs PaaS/SaaS dan container vs VM | Mengisi konfigurasi `Dockerfile` dan `provision.sh` pada folder proyek, menjalankan build dan simulasi mematikan service di lokal, menguji penghapusan baris pada `provision.sh`, lalu melengkapi analisis `README.md` dan `JURNAL.md` dengan hasil eksekusi nyata |