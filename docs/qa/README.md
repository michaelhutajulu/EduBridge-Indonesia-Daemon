# Laporan verifikasi lokal • 16 Desember 2026

Ruang lingkup meliputi isi V3, produk Streamlit, antarmuka HTML, folder deploy, analisis, dokumen dan rekaman. Bukti pengujian pada kandidat hasil ekstraksi ada di Uji_ekstraksi_kandidat.txt. SHA-256 ZIP dan jumlah berkas di catatan itu khusus kandidat sebelum penambahan laporan, penyempurnaan deklarasi AI dan dokumentasi akhir. Gunakan MANIFEST_SHA256.txt di akar untuk paket yang diterima. Manifest tidak mencakup dirinya sendiri. Berkas log kecil di docs/test_results.txt dan docs/validation.txt mendokumentasikan tahap data V3 sebelumnya.

## Lingkungan dan hasil

| Tahap | Hasil | Bukti |
|---|---|---|
| Arsip input | PASS | CRC arsip V3 dan 76 entri hash yang terdaftar, BASELINE_CHECK.txt. SHA-256 ZIP input `51667beea3ad03320c3ff4b7e1bf26ebcb848a0281fe2f7f9d06f93946817fd4`. Master prompt dalam arsip dan file terpisah identik. |
| Instalasi penuh | PASS | Python 3.12.16 di Debian 13 x86_64, venv baru. pip install -r requirements.txt dan pip check keluar 0. Lihat versions-linux.txt. Versi transitive Linux hanya sebagai rekaman. |
| Integrasi | PASS | 38 × 75. 38 nama unik dan fitur peta. Satu rasio PT kosong di Papua Selatan. 76 hitungan guru, 400 sel Ikhtisar dan 78 nilai kemiskinan sumber. Dua angka acuan APK/APM, DKI dan cakupan Luar Negeri diperiksa. |
| Peta | PASS | GDAL 3.10.3 dengan ST_IsValid menunjukkan 38 valid dari 38 pada data olahan, lihat Geo.txt. Validitas geometri tidak menjamin ketepatan batas administratif. |
| Unit dan regresi | PASS | 25 tes dasar dan 16 tes tambahan. Skor dan peringkat 228 kombinasi cocok acuan pada toleransi nilai absolut di bawah 0,0000001. Pengujian memakai data konstan, seri dan invalid yang hanya ada di kode tes. |
| Proses dari hasil ekstraksi | PASS | Uji CRC dan SHA, jalankan tes, prepare_data.py, preliminary_analysis.py, analysis.py, python -m src.ui.build, verifikasi hash lagi, tes lagi dan server lokal. Tidak ada perubahan byte setelah regenerasi pada lingkungan ini. Lihat Uji_ekstraksi_kandidat.txt untuk waktu dan kode keluar. |
| UI | PASS | Chromium 158 melalui Playwright 1.62.0, server lokal dan HTML file dengan jaringan dimatikan. Browser.txt dan sebelas tangkapan layar asli. |
| Folder deploy mandiri | PASS | Instalasi runtime di venv kedua menggunakan lima dependensi langsung. Integritas, pip check, pembuatan HTML identik, 16 tes, pemeriksaan antarmuka server. Deploy.txt berisi jejak. HTML untuk pemeriksaan luring diambil dari proyek utama setelah kecocokan berkas diverifikasi. |
| Dokumen | PASS lokal, PENDING ekspor | A4 3+1 halaman. DOCX memakai Times New Roman 12, spasi 1,5. Hasil render lokal dipantau visual, pratinjau PDF memakai Liberation Serif. Lihat Document_check.txt. URL publik dan hasil Word belum tersedia. |
| Rekaman | PASS lokal | Screen capture aplikasi aktual, 18 adegan, takarir terbuka. FFprobe 180 detik dan 2.160 frame. Decode FFmpeg tanpa galat. Pemeriksaan visual per adegan termasuk rangkaian Papua 16 → 31 → 8. Tidak ada trek audio. |
| Akses luar | NOT RUN | Publikasi, beban layanan, izin anonim, URL formulir, pemutaran video daring, unduhan eksternal dan penerimaan panitia belum diuji. |
| Windows dan perangkat fisik | NOT RUN | Tidak ada Word desktop, PowerShell Windows atau ponsel fisik pada mesin uji. Lebar layar disimulasikan di Chromium. Safari, Firefox, pembaca layar, operasi multiuser dan audit aksesibilitas penuh di luar bukti ini. |

## Skenario antarmuka

1. Buka Ringkasan, periksa jumlah provinsi dan KPI. Ubah keenam metrik, sorot dan klik wilayah, ubah zoom, tampilkan 38 peringkat dan unduh tabel.
2. Di Eksplorasi ganti SMA/SMK, periksa titik dan koefisien, buka distribusi dan urutkan nama. Uji tanpa pilihan, satu provinsi, CSV dan pemulihan semua wilayah.
3. Di Profil periksa Papua Tengah, DI Yogyakarta dan nilai N/A Papua Selatan. Bandingkan Papua Pegunungan dengan Sumatera Utara. Periksa ekspor dua baris, label paritas serta sumber.
4. Di Prioritas coba jumlah 99%, jumlah valid dengan bobot khusus, nilai negatif, pemulihan, enam kombinasi, filter tunggal dan lima teratas. Cocokkan skor dan peringkat setiap baris CSV dengan referensi.
5. Periksa empat tampilan masing-masing pada 1440×960, 768×1024 dan 375×812. Pastikan lebar halaman tidak melampaui viewport, tidak muncul NaN, muat ulang dapat digunakan dan tidak ada pengecualian JavaScript yang tidak tertangani. Tabel lebar boleh digeser di dalam area tabel. Waktu render diukur sampai elemen peta tersedia, bukan jaminan kinerja layanan publik.

## Reproduksi

Ikuti README.md di akar. Gunakan salinan baru untuk pengujian data. Manifest disusun dari berkas saat rilis. Skrip verifikasi menghitung kembali SHA-256 setiap entri dan menolak berkas hilang, diubah atau duplikat. Untuk tes lengkap browser, pasang requirements-tools.txt dan Chromium. Perintah pada log menyingkat alamat executable pengujian menjadi python dan chromium agar tidak ada jalur privat. Argumen --browser dapat dihilangkan saat menggunakan Chromium bawaan Playwright. Terminal server berjalan dengan `python -m streamlit run dashboard.py --server.headless=true --server.address=127.0.0.1 --server.port=8549` selama tes kandidat.

Kami meninjau potensi kesalahan keluaran dengan membandingkan mesin Python, keluaran browser dan tabel awal. Acuan awal memakai input yang sama sehingga perbandingan ini menguji konsistensi implementasi. Penelaahan sumber dan pemeriksaan silang tabel adalah bukti terpisah. Hasil numerik tidak menilai efektivitas kebijakan atau ketepatan data di luar cakupan publikasi.
