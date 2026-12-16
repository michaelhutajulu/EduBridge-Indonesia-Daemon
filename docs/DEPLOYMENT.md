# Publikasi dashboard untuk juri

Aplikasi dapat dijalankan tanpa akun di komputer sendiri. Publikasi memerlukan akun dan persetujuan tim. Belum ada alamat daring yang diklaim aktif. Simpan arsip kerja terpisah dari repositori yang akan dipublikasikan.

## 1. Pilih berkas yang tepat

Pakai isi **deploy/** dalam paket ini. Folder tersebut sudah memiliki dashboard.py, requirements.txt khusus runtime, .streamlit/config.toml, sumber Python dan JavaScript, CSS, font, bukti perhitungan, tes, atribusi dan enam input aplikasi. Tidak perlu mengunggah ZIP kerja, workbook, PDF publikasi, guidebook, draf, rekaman, identitas, data masuk, atau mesin virtual.

Jika ada perubahan sumber sejak ekstraksi, dari akar proyek jalankan `.\scripts\prepare_deploy.ps1` setelah setup. Hasilnya `deploy-baru`. Skrip menolak menimpa folder yang sudah berisi berkas. Untuk tujuan lain, gunakan `.\.venv\Scripts\python.exe scripts\prepare_deploy.py --output deploy-review`. Periksa dahulu bahwa versi baru lolos tes dan sesuai ringkasan.

## 2. Buat repositori GitHub yang bersih

1. Masuk ke akun tim, buat repositori kosong bernama edubridge-indonesia. Pilih visibilitas yang disetujui tim. Untuk akses langsung juri, pilih Public setelah memeriksa isinya. Jangan tambahkan README atau lisensi otomatis jika mengikuti perintah di bawah.
2. Salin URL HTTPS repositori kosong dari GitHub. Buka terminal PowerShell di akar EduBridge_Indonesia dan jalankan perintah berikut berurutan. Hentikan bila ada galat. Pastikan Git terpasang dan akun GitHub telah terhubung. Tidak perlu menyimpan token di berkas.
3. Periksa `git status` sebelum commit. Bila yang muncul mencakup data/raw, dokumen pribadi, .venv atau folder kompetisi, hentikan dan periksa lokasi terminal.

```powershell
Set-Location .\deploy
git init -b main
git add .
git status --short
git commit -m "Publikasi dashboard EduBridge Indonesia oleh Daemon"
$Repository = Read-Host "Tempel URL HTTPS repositori kosong tim"
git remote add origin $Repository
git push -u origin main
```

Buka repositori dan pastikan dashboard.py, requirements.txt dan .streamlit/config.toml terlihat di posisi yang benar. Jika menggunakan unggah berkas melalui web, periksa folder bertitik dan isi subfolder secara khusus. Jangan paksa penggantian riwayat Git bila repositori tujuan sudah berisi pekerjaan lain.

## 3. Terbitkan di Streamlit Community Cloud

1. Buka [Streamlit Community Cloud](https://share.streamlit.io/). Masuk dan hubungkan akun GitHub yang berwenang membuka repositori tersebut.
2. Pilih **Create app**, lalu **Yup, I have an app**. Pilih repositori tim, branch **main**, dan main file **dashboard.py**. Jika aplikasi berada di akar sesuai petunjuk, jangan tulis deploy/dashboard.py.
3. Buka **Advanced settings**, pilih **Python 3.12**, biarkan Secrets kosong dan simpan dengan **Save**. Pilih **Deploy**. Periksa log hingga aplikasi benar-benar terbuka.
4. Buka **Share** atau **App settings → Sharing**. Atur agar publik dapat melihat aplikasi. Salin URL HTTPS penampil dari aplikasi yang berhasil dimuat. Hindari URL pengaturan, localhost, atau tautan yang meminta akses.
5. Bila repositori privat, izin untuk membuka aplikasi dan membaca sumber bisa berbeda. Jika kode tidak dibuka untuk umum, serahkan salinan folder deploy melalui jalur yang diizinkan panitia, lalu uji hak akses juri.
6. Dokumentasi penyedia untuk [deployment](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy) dan [berbagi aplikasi](https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app). Label tombol bisa berubah.

## 4. Uji akses dari perangkat lain

- Buka tab privat tanpa akun GitHub atau Streamlit. Pastikan peta muncul. Pilih Papua Tengah dan lihat APS 44,69%. Ubah metrik, buka profil, lalu periksa SMA dan SMK.
- Di Pusat Prioritas pilih SMA dan provinsi Papua. Uji urutan 16, 31, 8 pada ketiga preset. Coba total 99% lalu pulihkan. Unduh CSV dan coba memuat ulang.
- Buka halaman yang sama dari ponsel melalui jaringan berbeda. Uji tautan di PDF hasil ekspor, video dan berkas sumber dengan sesi tanpa login. Minta satu rekan mengulangi dari awal.
- Catat tautan pada competition/submission/submission.json. Pengisian berkas ini tidak mengirim atau menerbitkan apa pun. Simpan bukti pemeriksaan tim secara terpisah.
- Pertahankan URL dan akses sampai pengumuman 22 Desember 2026. Periksa kembali setelah aplikasi lama tidak digunakan, sebelum demo dan selama penjurian.

## 5. Pemulihan

| Gejala | Pemeriksaan |
|---|---|
| Import gagal | Cocokkan Python 3.12 dan requirements.txt di akar repo. Periksa nama yang peka huruf besar/kecil. |
| Layar kosong atau peta tidak ada | Periksa keberadaan seluruh src termasuk JS, CSS dan TTF, enam berkas data/processed, serta konfigurasi. Coba browser baru tanpa pemblokir skrip. |
| Host meminta login | Ubah akses penampil, lalu buka dari sesi privat lain. Hak baca GitHub saja tidak menjamin aplikasi publik. |
| Aplikasi lambat saat bangun | Buka lebih awal, periksa log memori, dependensi dan aktivitas host. Tidak ada pekerjaan ekstraksi PDF saat runtime. Batas layanan dan waktu muat publik belum diuji. |
| Koneksi bermasalah saat presentasi | Siapkan EduBridge.html di laptop. Untuk URL publik cadangan, tim dapat memilih hosting statis yang mengizinkan skrip lokal dan mengunggah salinan EduBridge.html bernama index.html dengan berkas lisensi Plotly, DM Sans dan peta. Uji ulang dengan checklist yang sama sebelum menyusun PDF. |

Salinan lokal membantu latihan. Juri tetap memerlukan URL HTTPS yang dapat dibuka tanpa izin khusus.
