# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance
- Kendala saat konfigurasi upstream: blok `upstream app_backend` harus ditempatkan di dalam konteks `http` sebelum blok `server`, dan setiap perubahan `nginx/nginx.conf` memerlukan restart/recreate container `nginx` (`docker compose up -d --force-recreate nginx`) agar konfigurasi baru terbaca. Selain itu, saat beralih ke 1 instance vertical scaling, container orphan (`app2`, `app3`, `app4`) dibersihkan dengan `--remove-orphans`.

## Hasil Load Test Horizontal (3 instance)
- Distribusi request per instance: `app1 = 105 (35.0%)`, `app2 = 91 (30.3%)`, `app3 = 104 (34.7%)` pada load test 300 request (`concurrency 30`), dengan hasil `300 sukses / 0 gagal`, total durasi `0,81 s` (`372,50 req/s`), latensi rata-rata `74,55 ms` (min `54,97 ms`, max `120,90 ms`), dan latensi P95 `99,73 ms` (bukti tersimpan di `bukti/horizontal_3_instance.txt` dan `bukti/ps_3_instance.txt`).

## Hasil Setelah Scale-up (4 instance)
- Distribusi request per instance: `app1 = 75 (25.0%)`, `app2 = 75 (25.0%)`, `app3 = 75 (25.0%)`, `app4 = 75 (25.0%)` pada load test 300 request (`concurrency 30`), dengan hasil `300 sukses / 0 gagal`, total durasi `0,70 s` (`427,19 req/s`), latensi rata-rata `65,71 ms` (min `55,27 ms`, max `106,48 ms`), dan latensi P95 `87,96 ms` (bukti tersimpan di `bukti/horizontal_4_instance.txt` dan `bukti/ps_4_instance.txt`).

## Hasil Vertical Scaling (1 instance besar)
- Latensi/kegagalan dibanding horizontal: `app1-vertical` menangani `230` request sukses (`100,0%` dari yang berhasil), namun mengalami `70` kegagalan (`ERROR(TimeoutError): 70`) pada uji 300 request (`concurrency 30`). Total durasi naik menjadi `15,28 s` (`19,64 req/s`), latensi rata-rata melonjak ke `1387,66 ms` (min `56,34 ms`, max `5041,90 ms`), dan P95 mencapai `5033,87 ms`—jauh lebih lambat dan rawan timeout dibanding horizontal scaling yang sukses 100% di bawah 1 detik (bukti tersimpan di `bukti/vertical_1_instance.txt` dan `bukti/ps_vertical_1_instance.txt`).

## Skenario Mematikan 1 Instance (`app2`) Saat Load Test Berjalan
- Waktu/perintah yang dijalankan: menjalankan load test (`--requests 5000 --concurrency 30`, durasi `10,99 s`), lalu di tengah proses menjalankan `docker compose stop app2` dan menyalakannya kembali dengan `docker compose start app2` setelah load test selesai.
- Hasil yang teramati:
  - Jumlah request sukses vs gagal: `5000 sukses / 0 gagal` (`455,09 req/s`, latensi rata-rata `65,44 ms`, min `54,21 ms`, max `163,35 ms`, P95 `80,16 ms`).
  - Distribusi setelah `app2` dihentikan: `app2` hanya menangani `875` request (`17,5%`), sedangkan trafik yang masuk saat `app2` berhenti dialihkan ke `app1` (`2062` request / `41,2%`) dan `app3` (`2063` request / `41,3%`), sehingga seluruh request tetap terlayani tanpa kegagalan.
  - Bukti tersimpan di: `bukti/failover_stop_app2.txt`.

## Log Penggunaan AI

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-11-30 | Gemini | Meminta kelengkapan kode `app.py`, `nginx.conf`, `docker-compose.yml`, `load_test.py`, panduan eksperimen, dan penyusunan `JURNAL.md` serta `README.md` untuk Tugas 10 | Memberikan implementasi `app.py` dengan `INSTANCE_ID`, konfigurasi `upstream` + `proxy_pass` Nginx, script load test konkuren dengan metrik latensi/distribusi, langkah uji failover & vertical scaling, serta draf jurnal dan README | Menyalin dan menyesuaikan file proyek per skenario (3 instance, 4 instance, failover `stop app2`, dan vertical scaling), menjalankan seluruh pengujian di lokal, lalu mengisi angka hasil nyata ke `JURNAL.md` dan `README.md` |