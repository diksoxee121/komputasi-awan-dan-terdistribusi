# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** Kelompok FoodGo (Dwi Surya Andika — IF-04-04)

## Factor I — Codebase

**Temuan:** Aplikasi berada di repository yang sama (`diksoxee121/komputasi-awan-dan-terdistribusi`), namun `bad_app.py` menyisipkan asumsi lingkungan lokal dan kredensial di dalam kode sehingga tidak aman untuk dipakai lintas *deploy* (lokal, staging, produksi) tanpa mengedit file sumber.

**Perbaikan:** Mempertahankan satu *codebase* di Git (`app/bad_app.py` dibiarkan sebagai bukti *before*, sedangkan perbaikan diletakkan di `app/fixed_app.py` dan `app/requirements.txt`) sambil memisahkan seluruh nilai spesifik *environment* ke *environment variable*.

## Factor II — Dependencies

**Temuan:** `bad_app.py` mengimpor `requests`, tetapi tidak ada deklarasi dependensi maupun penguncian versi di `app/requirements.txt` (atau file manifes paket lainnya). Akibatnya, saat dipindah ke mesin lain atau *build* otomatis, instalasi bisa gagal atau mendapatkan versi berbeda yang memicu *breaking change*.

**Perbaikan:** Menambahkan `app/requirements.txt` dengan versi terkunci:
```text
requests==2.32.3

## Factor III — Config
Temuan 1: DATABASE_URL (postgresql://admin:SuperSecret123@db.internal.foodgo.com:5432/orders), PAYMENT_API_KEY (sk_live_4f9a8b2c1d3e4f5a6b7c8d9e0f1a2b3c), dan URL endpoint payment gateway ditulis hardcoded langsung di dalam bad_app.py.
Perbaikan 1: Memindahkan pembacaan konfigurasi ke os.getenv() di fixed_app.py (DATABASE_URL, PAYMENT_API_KEY, PAYMENT_NOTIFY_URL, APP_ENV), tanpa menyimpan secret di kode.

Temuan 2: LOG_PATH ditulis hardcoded ke path lokal macOS developer (/Users/developer-a/foodgo/logs/app.log), yang tidak ada di Windows (C:\Users\ASUS\...) maupun di server Linux produksi.
Perbaikan 2: Mengganti default path menjadi path relatif berbasis Path(__file__).resolve().parent / "logs" / "app.log" yang bisa di-override lewat environment variable LOG_PATH, serta membuat folder induk otomatis (mkdir(parents=True, exist_ok=True)).

Mengapa Environment Variable Lebih Baik daripada Hardcoded?
Menyimpan config di environment variable memisahkan kode dari data rahasia dan detail infrastruktur. Skenario kegagalan konkret jika dilanggar:

Kredensial bocor ke repo publik: secret seperti PAYMENT_API_KEY atau DATABASE_URL ikut ter-commit ke GitHub, sehingga bisa disalahgunakan bot pemindai kredensial dalam hitungan menit (wajib rotasi kunci dan pembersihan riwayat Git).

Konflik rotasi & multi-environment: mengganti password DB atau endpoint produksi memaksa commit ulang kode dan berisiko menimpa konfigurasi staging/lokal.