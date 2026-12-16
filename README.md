# EduBridge Indonesia

**Dashboard Analitik dan Sistem Prioritas Pemerataan Akses Pendidikan Menengah di Indonesia Berbasis Data**

Tim Daemon • Institut Teknologi Del • Pendidikan • AI & Coding Dashboard Challenge 2026 kategori Mahasiswa

Kami membandingkan akses sekolah usia 16–18 di 38 provinsi dan menelusuri alasan di balik urutan wilayah yang perlu dikaji. Nilai rendah pada satu indikator dapat memerlukan tindak lanjut yang berbeda dari nilai rendah pada indikator lain. Dashboard memisahkan partisipasi, retensi, kondisi ekonomi dan skala penduduk.

## Mulai dalam satu menit

1. Ekstrak seluruh ZIP ke folder pendek, misalnya `D:\EduBridge`. Buka `EduBridge_Indonesia`. Hindari membuka langsung dari dalam ZIP.
2. Klik dua kali **EduBridge.html** dan buka dengan Chrome atau Edge modern. Tidak perlu memasang Python untuk melihat dan menggunakan versi ini. Data, font dan grafik tertanam. Tautan pustaka eksternal memerlukan internet.
3. Pada peta pilih Papua Tengah. Buka profil, bandingkan dengan Papua Pegunungan dan periksa putus sekolah SMA. Buka Prioritas, pilih Papua, lalu tekan Dasar, Fokus akses dan Fokus retensi. Verifikasi peringkat 16 → 31 → 8.
4. Untuk publikasi gunakan **deploy/** dan baca **docs/DEPLOYMENT.md**. Untuk pengumpulan, buka **competition/submission/README.md**. Hindari mengunggah ZIP kerja lengkap ke repositori publik.

> Pengumpulan menurut guidebook berakhir 16 Desember 2026 pukul 23.59 WIB. Kiriman pertama dinilai. Aplikasi lokal dan bahan sudah tersedia. Akses publik, font PDF akhir, administrasi, unggah dan pengiriman masih harus dituntaskan tim.

## Streamlit di Windows

Siapkan Python 3.12 64-bit dengan pip. Dari File Explorer buka folder yang memuat dashboard.py, klik bilah alamat, ketik powershell lalu Enter. Internet diperlukan pada pemasangan awal. Setup memakai lingkungan virtual di proyek dan tidak memerlukan administrator.

```powershell
.\scripts\setup.ps1
.\scripts\test.ps1
.\scripts\run.ps1
```

Setelah pemasangan, cukup jalankan `.\scripts\run.ps1`. Buka alamat lokal yang tercetak di terminal. Port bawaan biasanya 8501. Tekan Ctrl+C di terminal untuk menghentikan server. Jika skrip PowerShell tidak diizinkan oleh kebijakan komputer, jalankan perintah Python berikut tanpa mengubah kebijakan.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m streamlit run dashboard.py --server.address=127.0.0.1
```

Jika `py` tidak tersedia dan `python --version` sudah 3.12, gunakan `python` pada baris pertama. Bila port sibuk, tambahkan `--server.port=8502`. Di Linux atau macOS, gunakan `python3.12 -m venv .venv` lalu `.venv/bin/python` sebagai pengganti executable Windows. Bila lingkungan telah diaktifkan dan dependensi terpasang cukup gunakan `python -m streamlit run dashboard.py`.

## Membaca hasil

- **Ringkasan** memuat empat angka utama, peta dengan enam pilihan indikator, partisipasi menurut usia dan peringkat provinsi. Gunakan daftar nama bila wilayah terlalu kecil. Geser peta setelah memperbesar.
- **Eksplorasi** menampilkan skala penduduk dan kemiskinan terhadap APS. Pilih jenjang, saring wilayah, periksa distribusi, pilih titik atau nama provinsi. Tabel dapat diurutkan dan diunduh. Acuan nasional tetap. Angka yang dihitung untuk kelompok berubah mengikuti filter.
- **Profil Provinsi** menyandingkan dua wilayah dengan acuan yang sesuai, termasuk rasio guru, partisipasi, data administratif dan Rapor. Setiap rekomendasi memiliki pemicu, pelaksana dan ukuran pemantauan.
- **Prioritas** memuat kontribusi dan peringkat pada tiga pilihan tujuan atau bobot buatan pengguna. Total harus 100%. Filter peringkat hanya memengaruhi tampilan dan ekspor. Metode & data dapat dibuka dari semua halaman.

APS 16–18 nasional 77,91%. Dari 23 provinsi di bawahnya, 12 mempunyai penduduk usia 16–18 di atas median provinsi. Perbedaan periode melarang penafsiran angka tersebut sebagai hitungan remaja di luar sekolah. Kami membedakan kondisi Papua Tengah yang memiliki APS paling rendah dari Papua Pegunungan yang menempati urutan pertama pada bobot dasar. Rincian terdapat di `reports/eda/TEMUAN.md` dan `docs/METODE.md`.

## Audit dan reproduksi

Pada salinan baru, periksa lebih dulu integritas dengan `python scripts/verify.py`. Manifest SHA-256 memuat semua berkas rilis kecuali dirinya sendiri. Berkas yang diedit atau dihasilkan ulang pada sistem operasi lain dapat memiliki hash berbeda, misalnya karena karakter akhir baris. Gunakan salinan kerja untuk pengembangan.

Setelah mengaktifkan lingkungan Python 3.12 yang berisi requirements.txt, jalankan dari akar sesuai urutan berikut. Di PowerShell tanpa aktivasi, ganti setiap `python` dengan `.\.venv\Scripts\python.exe`.

```text
python -X utf8 prepare_data.py
python -X utf8 preliminary_analysis.py
python -X utf8 analysis.py
python -X utf8 -m src.ui.build
python -X utf8 -m unittest discover -s tests -v
```

Perintah di atas membuat ulang data olahan, analisis dan HTML. Input asli tetap utuh. Dua perbaikan geometri dan ekstrak teks Ikhtisar sudah ada. GDAL dan Poppler hanya dibutuhkan untuk membuat ulang tahapan khusus tersebut. Setelah mengubah data, periksa ulang seluruh narasi, uji, video dan PDF serta buat ulang deploy dan dataset dalam folder baru. Gunakan `python scripts/prepare_deploy.py --dataset --output dataset-review`.

### Verifikasi browser opsional

```text
python -m pip install -r requirements-tools.txt
python -m playwright install chromium
```

Biarkan server aktif di terminal pertama. Dari terminal kedua dengan lingkungan sama jalankan `python scripts/check_ui.py --url http://127.0.0.1:8501`. Sesuaikan port. Opsi `--screens` memperbarui bukti di docs/qa sehingga gunakan salinan kerja. Opsi `--browser` menerima jalur executable Chromium. Tes menjalankan interaksi nyata dan unduhan CSV, kemudian memeriksa versi HTML tanpa jaringan. Lihat docs/qa/README.md untuk hasil, keterbatasan dan versi. Tidak perlu memasang alat perekaman untuk menjalankan produk.

## Peta berkas

| Lokasi | Isi |
|---|---|
| `dashboard.py`, `.streamlit`, `src` | Aplikasi utama, konfigurasi, perhitungan, tampilan dan font |
| `deploy` | Salinan kecil siap untuk repositori dan Streamlit, dengan tes tersendiri |
| `data/raw`, `data/external` | Workbook dan PDF asli, peta serta atribusi |
| `data/processed` | Tabel bersih, acuan dan GeoJSON |
| `docs`, `reports/eda` | Sumber, kamus, batas metode, log keputusan, bukti hasil dan uji |
| `tests`, `scripts` | Uji regresi, setup, pembuatan paket deployment, video dan dokumen |
| `competition/guidebook` | Pedoman panitia |
| `competition/submission` | Checklist, konfigurasi, draf, folder final, dataset, video dan bahan final |
| `perbaikan.md`, `CHANGELOG.md` | Status terbaru dan riwayat perubahan |

Sumber asli dan riwayat master prompt disimpan untuk penelusuran internal. Hak data tetap pada para penyedia. Atribusi peta, font dan Plotly tercantum di aplikasi, docs dan folder lisensi. Kami mengungkapkan bantuan ChatGPT dan Codex dalam tabel pada halaman ketiga ringkasan. Tim perlu meninjau seluruh materi sebelum pengumpulan.
