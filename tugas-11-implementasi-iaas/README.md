# Tugas 11 — Implementasi IaaS (Simulasi VM Linux Kustom FoodGo)
1. Dwi Surya Andika (103072400003) ## 3&4. Perbedaan Docker Container vs. VM Sungguhan & Keterbatasan Simulasi & 4. Estimasi Kebutuhan & Biaya Jika Di-deploy ke Cloud Nyata (AWS EC2)
2. Krisna Wahyudi Pratama (103072400048) ## 2.Mengapa Skenario Ini Termasuk IaaS (Bukan PaaS/SaaS)?
3. Rizqi Rahmatullah (103072400018) ## 1. Skenario Otomasi yang Dipilih

## 1. Skenario Otomasi yang Dipilih
Skenario yang diimplementasikan adalah **Health Check Periodik** untuk memantau layanan internal perusahaan (`http://localhost:8000`). Saat container (*simulasi VM*) pertama kali menyala melalui `ENTRYPOINT ["./provision.sh"]` (menyerupai mekanisme *cloud-init / user-data script* pada VM cloud), script otomatis menyiapkan direktori layanan, menjalankan service internal di port `8000`, lalu melakukan pengecekan kesehatan setiap 5 detik menggunakan `curl` dan mencatat hasilnya ke `/opt/provision/provision.log`.

## 2. Mengapa Skenario Ini Termasuk IaaS (Bukan PaaS/SaaS)?
Dalam model layanan komputasi awan (**Shared Responsibility Model**):
- **Penyedia Infrastruktur (Cloud Provider / Host Docker)** hanya menyediakan lapisan fisik/virtualisasi dasar: komputasi (CPU, RAM), penyimpanan, jaringan, dan *base OS image* (`ubuntu:22.04`).
- **Pengguna / Tim DevOps Perusahaan** bertanggung jawab penuh mengelola sistem operasi tamu (*guest environment*), instalasi dependensi sistem (`apt-get install curl python3 procps`), konfigurasi direktori, hingga script otomasi operasional (`provision.sh`) dan pemantauan prosesnya.

Skenario ini **bukan PaaS** karena pengguna tidak sekadar mengunggah kode aplikasi ke *runtime* terkelola tanpa mengurus paket OS/daemon, dan **bukan SaaS** karena pengguna tidak memakai perangkat lunak jadi, melainkan membangun dan mengonfigurasi server Linux kustom dari level sistem operasi.

## 3. Perbedaan Docker Container vs. VM Sungguhan & Keterbatasan Simulasi
| Aspek | Docker Container (Simulasi Tugas Ini) | Virtual Machine (VM) Sungguhan |
|---|---|---|
| **Isolasi Kernel** | Berbagi kernel OS yang sama dengan host melalui *namespaces* dan *cgroups*. | Memiliki kernel OS sendiri yang terisolasi penuh di atas *hypervisor* (KVM, Xen, Hyper-V). |
| **Overhead & Startup** | Sangat ringan (MB), startup dalam hitungan detik tanpa booting kernel baru. | Lebih berat (GB), memerlukan alokasi RAM/CPU tetap dan proses booting OS lengkap. |
| **Keamanan & Isolasi** | Isolasi level proses; kerentanan pada kernel host berpotensi berdampak ke container. | Isolasi level hardware virtual; jauh lebih kuat untuk *multi-tenant* yang tidak saling percaya. |
| **Use Case Cocok** | Microservices, CI/CD, otomasi ringan, lingkungan aplikasi homogen. | Aplikasi monolitik legacy, kebutuhan OS berbeda dari host, isolasi keamanan ketat. |

**Kapan simulasi Docker tidak cukup merepresentasikan IaaS asli:**
1. Perusahaan membutuhkan **kernel Linux versi kustom**, modul kernel khusus (misalnya eBPF/driver perangkat keras tertentu), atau pengaturan parameter kernel tingkat rendah yang tidak diizinkan diubah dari dalam container.
2. Perusahaan membutuhkan **sistem operasi yang berbeda total dari kernel host** (misalnya menjalankan VM Windows Server di atas host Linux tanpa emulasi penuh).
3. Pengujian keamanan jaringan/firewall tingkat hipervisor, *live migration* VM antar-host fisik, atau kepatuhan isolasi *multi-tenant* tingkat tinggi.

## 4. Estimasi Kebutuhan & Biaya Jika Di-deploy ke Cloud Nyata (AWS EC2)
Untuk menjalankan script otomasi ringan (*health check* + satu service internal ringan), spesifikasi minimal seperti **AWS EC2 `t2.micro`** (atau `t3.micro`) sudah mencukupi:
- **Spesifikasi**: `1 vCPU`, `1 GiB RAM`, penyimpanan `8–20 GiB EBS gp3`, OS `Ubuntu Server 22.04 LTS`.
- **Skema Free Tier**: Akun baru AWS mendapatkan **750 jam/bulan** pemakaian `t2.micro`/`t3.micro` Linux selama 12 bulan pertama (cukup untuk 1 instance menyala 24/7 selama sebulan) serta `30 GB` penyimpanan EBS.
- **Estimasi Biaya Setelah Keluar dari Free Tier** (asumsi region *Asia Pacific / Singapore `ap-southeast-1`*):
  - Compute `t2.micro` On-Demand: sekitar **$0.0146/jam** × 730 jam/bulan ≈ **$10.66/bulan** (atau sekitar **$9.64/bulan** menggunakan `t3.micro` di ~$0.0132/jam).
  - Storage EBS `gp3` `10 GiB`: sekitar **$0.96/bulan** (~$0.096/GB-bulan).
  - **Total estimasi**: sekitar **$10.60 – $11.60 per bulan** (sekitar **Rp170.000 – Rp190.000/bulan**), belum termasuk biaya transfer data keluar (*egress*) jika trafik eksternal besar.

## 5. Bukti Otomasi Berjalan
Bukti hasil eksekusi container dan pengujian kegagalan service tersimpan di folder `bukti/`:
- `bukti/health_check.log`: Catatan log otomatis dari `/opt/provision/provision.log` yang menunjukkan transisi status dari `[OK] Service sehat` menjadi `[PERINGATAN] Service tidak merespons` setelah proses service dihentikan.
- `bukti/container_info.txt`: Informasi metadata container dari `ubuntu:22.04`.
- `bukti/01_health_check_berjalan.png`: Screenshot terminal saat build, run, dan pengujian deteksi service mati.