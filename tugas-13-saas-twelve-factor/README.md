### 4. `README.md`

```markdown
# Tugas 13 — SaaS & Twelve-Factor App

Ringkasan audit dan perbaikan aplikasi contoh FoodGo (`app/bad_app.py`) sesuai prinsip Twelve-Factor App (fokus Factor I, Factor II, dan Factor III).

## Ringkasan Temuan & Perbaikan
- **Factor I (Codebase):** Satu repository Git dipertahankan; `app/bad_app.py` dibiarkan utuh sebagai bukti *before*, perbaikan disimpan di `app/fixed_app.py`.
- **Factor II (Dependencies):** Menambahkan `app/requirements.txt` dengan versi terkunci (`requests==2.32.3`).
- **Factor III (Config):** Memindahkan `DATABASE_URL`, `PAYMENT_API_KEY`, `PAYMENT_NOTIFY_URL`, dan `LOG_PATH` ke *environment variable* (`os.getenv`), serta menghapus path `/Users/developer-a/...`.

## Dokumen & Bukti
- Laporan lengkap: [`AUDIT-TEMPLATE.md`](AUDIT-TEMPLATE.md)
- Jurnal proses: [`JURNAL.md`](JURNAL.md)
- Bukti uji coba: folder `bukti/` (`01_bad_app_check.png`, `02_fixed_app_run.png`, `03_git_diff_fixed.png`)