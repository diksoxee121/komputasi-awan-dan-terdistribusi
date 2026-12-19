# Tugas 12 — Implementasi PaaS (FoodGo Web Service)

## 1. Link Aplikasi Aktif
- **URL Publik (Home)**: https://diksoxeee.pythonanywhere.com/`
- **Endpoint Health Check**: https://diksoxeee.pythonanywhere.com/health

Bukti tampilan aplikasi di browser dan dashboard platform tersimpan di folder `bukti/`:
- `bukti/03_browser_home_dan_health.png`
- `bukti/01_render_config_dan_build.png`
- `bukti/02_render_live_service.png`

## 2. Hal yang Tidak Perlu Diurus Sendiri Dibanding IaaS (Tugas 11)
Pada Tugas 11 (simulasi IaaS dengan `Dockerfile` dan `provision.sh`), pengembang harus menentukan base OS, menginstal paket sistem (`curl`, `python3`, `procps`), mengatur proses/port, serta mengurus alur startup secara manual. Pada pendekatan PaaS (Render), hal-hal berikut ditangani otomatis oleh platform:
- **OS & *security patching* dasar**: pemeliharaan sistem operasi host/runtime dan patch keamanan tidak dikelola manual oleh tim pengembang.
- **Instalasi & konfigurasi runtime/web server**: Render menyiapkan lingkungan Python dan menjalankan aplikasi WSGI (`gunicorn app:app`) berdasarkan konfigurasi build/start.
- **Manajemen port & routing publik**: binding port dinamis (`PORT`) serta ekspos URL publik dikelola platform.
- **Sertifikat TLS/HTTPS**: sertifikat HTTPS (`https://...`) disediakan otomatis tanpa konfigurasi reverse proxy/certbot manual.

## 3. Perbandingan Tanggung Jawab (PaaS vs. Pengguna/Tim DevOps)
| Aspek | Tanggung Jawab Platform PaaS (Render) | Tanggung Jawab Tim Pengembang / Kelompok |
|---|---|---|
| **Kode Aplikasi & Endpoint** | Menjalankan kode yang di-deploy sesuai *start command* | Menulis dan memelihara kode Flask (`app/app.py`, endpoint `/` dan `/health`) serta `requirements.txt` |
| **Dependensi Aplikasi** | Menjalankan `pip install -r requirements.txt` saat proses *build* | Menentukan versi paket yang tepat dan kompatibel di `requirements.txt` |
| **Runtime & Web Server** | Menyediakan lingkungan Python & menjalankan proses web server (`gunicorn`) | Memastikan aplikasi *stateless* / siap dijalankan lewat WSGI dan membaca `PORT` bila diperlukan |
| **OS, Patching & Networking** | Menjaga OS dasar, *patching* infrastruktur, jaringan, dan HTTPS otomatis | Mengatur konfigurasi level aplikasi / environment variable yang dibutuhkan aplikasi |
| **Ketersediaan & *Sleep/Wake*** | Mengelola *compute*, *health check* platform, dan *sleep* pada *free tier* | Memastikan konfigurasi valid, memantau log deploy, dan membuka link saat penilaian agar tidak *cold start* lama |

## 4. Keterbatasan PaaS: Jika Butuh Library OS Khusus atau Driver
Jika aplikasi membutuhkan **library sistem operasi khusus, modul/driver kernel tertentu, atau utilitas biner OS yang tidak tersedia** di lingkungan standar PaaS:
- Proses *build* di PaaS dapat gagal karena paket sistem tidak ditemukan atau tidak memiliki hak akses untuk menginstal *driver*/modul kernel.
- Batasan *sandbox*/lingkungan terkelola PaaS mencegah modifikasi kernel atau akses perangkat keras tingkat rendah.

**Kapan IaaS atau container kustom (seperti Tugas 11) lebih tepat?**
Ketika aplikasi bergantung pada paket/library OS spesifik, konfigurasi sistem kustom, skrip *provisioning* tingkat OS, atau isolasi/kontrol lingkungan yang lebih luas yang tidak diakomodasi oleh *runtime* standar PaaS.