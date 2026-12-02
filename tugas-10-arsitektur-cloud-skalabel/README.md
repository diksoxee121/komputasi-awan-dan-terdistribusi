# Tugas 10 — Arsitektur Cloud yang Skalabel (Simulasi Load Balancing TicketGo)

1. Dwi Surya Andika (103072400003) ## 3. Keterbatasan Simulasi Lokal vs. Auto-Scaling Cloud Nyata
2. Krisna Wahyudi Pratama (103072400048) ## 2.Perbandingan Horizontal Scaling vs. Vertical Scaling
3. Rizqi Rahmatullah (103072400018) ## 1. Bukti Distribusi Beban (Load Test Horizontal)

## 1. Bukti Distribusi Beban (Load Test Horizontal)

Pengujian dilakukan ke `http://localhost:8080/` menggunakan `load_test.py` (`--requests 300 --concurrency 30`):

- **Horizontal Scaling — 3 Instance (`app1`, `app2`, `app3`)**:
  - `app1`: `105` request (`35.0%`)
  - `app2`: `91` request (`30.3%`)
  - `app3`: `104` request (`34.7%`)
  - Sukses / Gagal: `300 / 0` | Durasi: `0.81 s` (`372.50 req/s`)
  - Latensi: Avg `74.55 ms` | Min `54.97 ms` | Max `120.90 ms` | P95 `99.73 ms`
- **Scale-up Manual — 4 Instance (`app1`, `app2`, `app3`, `app4`)**:
  - `app1`: `75` request (`25.0%`)
  - `app2`: `75` request (`25.0%`)
  - `app3`: `75` request (`25.0%`)
  - `app4`: `75` request (`25.0%`)
  - Sukses / Gagal: `300 / 0` | Durasi: `0.70 s` (`427.19 req/s`)
  - Latensi: Avg `65.71 ms` | Min `55.27 ms` | Max `106.48 ms` | P95 `87.96 ms`
- **Uji Failover (`docker compose stop app2` saat 5000 request berjalan)**:
  - `app1`: `2062` (`41.2%`) | `app2`: `875` (`17.5%`) | `app3`: `2063` (`41.3%`)
  - Sukses / Gagal: `5000 / 0` | Durasi: `10.99 s` (`455.09 req/s`) | Latensi Avg `65.44 ms` | P95 `80.16 ms`

Seluruh output tersimpan di folder `bukti/`.

## 2. Perbandingan Horizontal Scaling vs. Vertical Scaling

Berdasarkan hasil eksperimen pada `300` request (`concurrency 30`):

| Aspek                         | Horizontal Scaling (3–4 Instance)                                   | Vertical Scaling (1 Instance Besar `app1-vertical`)                |
| ----------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------ |
| **Sukses / Gagal**            | `300 / 0` (3 instance) dan `300 / 0` (4 instance)                   | `230 / 70` (`ERROR(TimeoutError): 70`)                             |
| **Total Durasi & Throughput** | `0.81 s` (`372.50 req/s`) → `0.70 s` (`427.19 req/s`)               | `15.28 s` (`19.64 req/s`)                                          |
| **Latensi Avg / P95**         | `74.55 ms` / `99.73 ms` (3 inst) → `65.71 ms` / `87.96 ms` (4 inst) | `1387.66 ms` / `5033.87 ms`                                        |
| **Ketahanan Kegagalan**       | Tinggi (saat `app2` dimatikan, trafik dialihkan ke `app1` & `app3`) | Rendah (_single point of failure_; antrean menumpuk di 1 instance) |

**Kesimpulan untuk skenario _thundering herd_ TicketGo:** **Horizontal scaling** jauh lebih tangguh dibanding vertical scaling. Ketika lonjakan pengguna terjadi bersamaan (seperti pembukaan tiket konser TicketGo), menambah jumlah instance membagi koneksi dan antrean request ke banyak node sekaligus serta memberikan toleransi kesalahan (_fault tolerance_) jika satu node melambat atau mati. Pada vertical scaling, seluruh beban menumpuk pada satu titik sehingga antrean cepat penuh dan memicu timeout.

## 3. Keterbatasan Simulasi Lokal vs. Auto-Scaling Cloud Nyata

- **Manual vs. Otomatis Berbasis Metrik**: Pada simulasi Docker Compose ini, penambahan/pengurangan instance (`app4` atau pengurangan ke 1 instance), perubahan konfigurasi `nginx/nginx.conf`, serta eksekusi perintah dilakukan **secara manual**. Sebaliknya, pada layanan cloud sungguhan (seperti AWS Auto Scaling Group), penambahan dan pengurangan kapasitas berlangsung **secara otomatis** berdasarkan metrik real-time (misalnya utilisasi CPU, jumlah request/RPS, atau latensi) tanpa campur tangan manusia.
- **Komponen yang Diperlukan untuk Automasi**:
  1. **Metric Collector**: Mengumpulkan metrik kinerja tiap instance (CPU, memori, jumlah koneksi aktif, RPS, latensi) secara berkala.
  2. **Health Check**: Memeriksa status kesehatan dan kesiapan tiap instance agar load balancer hanya mengirim trafik ke instance yang sehat dan auto-scaler dapat mengganti instance yang gagal.
  3. **Auto-Scaler & Dynamic Load Balancer / Service Discovery**: Menilai kebijakan ambang batas (_scaling policy_) untuk menambah/mengurangi instance secara otomatis sekaligus memperbarui daftar target backend pada load balancer secara dinamis.
