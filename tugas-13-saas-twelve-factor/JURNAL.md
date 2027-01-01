# Jurnal Proses — Tugas 13

## Proses audit
- Pelanggaran yang ditemukan pertama kali vs yang baru ketemu setelah diskusi ulang: Kredensial *hardcoded* (`DATABASE_URL`, `PAYMENT_API_KEY`), `requests` tanpa `requirements.txt`, dan path `/Users/developer-a/foodgo/logs/app.log` langsung teridentifikasi; setelah pengecekan ulang, URL *payment gateway* yang ikut di-*hardcode*, ketiadaan *timeout* pada `requests.post`, serta pemisahan bukti *before/after* di *codebase* ikut dicatat.

## Proses perbaikan
- Kendala saat membuat `fixed_app.py`: Memastikan *default* path log lintas OS (Windows/Linux) tidak gagal saat folder `logs/` belum ada, serta menjaga agar `app/bad_app.py` tetap tidak termodifikasi.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2027-01-01 | Gemini | Meminta audit `bad_app.py`, `fixed_app.py`, `requirements.txt`, `AUDIT-TEMPLATE.md`, `README.md`, dan `JURNAL.md` untuk Tugas 13 | Memetakan pelanggaran Factor I–III, memakai `os.getenv` + `Path`, mengunci `requests==2.32.3`, dan menyusun laporan audit | Menempelkan file ke `tugas-13-saas-twelve-factor/`, menguji jalannya `fixed_app.py` di PowerShell, menyimpan *screenshot* ke `bukti/`, lalu *commit* & *push* |