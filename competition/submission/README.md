# Kendali pengumpulan Daemon

**Institut Teknologi Del • Pendidikan • AI & Coding Dashboard Challenge 2026, Mahasiswa**

**EduBridge Indonesia: Dashboard Analitik dan Sistem Prioritas Pemerataan Akses Pendidikan Menengah di Indonesia Berbasis Data**

Tema panitia “Data for Better Future: From Data to Insight, From Insight to Solution”. Acuan berupa guidebook dalam `competition/guidebook`. Ketentuan halaman 7–8 dan 11–12 menetapkan batas 16 Desember 2026 pukul 23.59 WIB. Pengumpulan pertama yang dinilai. Tautan dan berkas harus tetap aktif sampai pengumuman pada 22 Desember 2026. Pakai waktu untuk pemeriksaan sebelum mengirim. Jangan kirim draf untuk sekadar mencoba formulir.

**Status saat paket dibuat** • Produk lokal dapat digunakan. URL publik, PDF final dengan font yang ditentukan, unggah video dan berkas, pemeriksaan tanpa login, administrasi dan pengiriman belum dikonfirmasi. Tidak ada formulir yang diisi atau dikirim oleh aplikasi. Nama berkas menggunakan Daemon dan InstitutTeknologiDel sesuai contoh panitia.

## Enam kebutuhan pengumpulan, halaman 11–12

| Berkas atau tautan | Bahan di paket kerja | Yang harus dilakukan tim |
|---|---|---|
| 1. Dashboard publik beserta PDF utama | `drafts/DRAF_DASHBOARD_Daemon_InstitutTeknologiDel.docx`, `../../deploy/` | Ikuti `../../docs/DEPLOYMENT.md`. Uji HTTPS tanpa login. Buat `DASHBOARD_Daemon_InstitutTeknologiDel.pdf` setelah URL tersedia. |
| 2. Ringkasan PDF | `drafts/RINGKASAN_Daemon_InstitutTeknologiDel.docx` dan pratinjau PDF 3 halaman | Telaah isi dan deklarasi AI. Ekspor ulang Word ke `RINGKASAN_Daemon_InstitutTeknologiDel.pdf` dengan Times New Roman 12 pt, spasi 1,5 dan A4. |
| 3. Dataset atau tautan sumber | `dataset/` berisi CSV, GeoJSON, sumber, kamus, audit, lisensi dan hasil analisis | Jika formulir meminta berkas, kompres isi folder dataset. Jika meminta tautan, unggah folder ini dalam mode baca dan uji akses tanpa izin khusus. |
| 4. Tautan video | `video/Demo_EduBridge_Daemon.mp4`, takarir dan naskah | Tonton sampai akhir, unggah, salin tautan penampil dan uji tanpa login. |
| 5. Source code atau berkas proyek | `../../deploy/` untuk aplikasi dengan tes dan data siap jalan. Kode ETL dan analisis lengkap ada di akar ZIP kerja. | Lampirkan sumber yang dapat diunduh juri. Gunakan repositori deploy atau arsip berisi folder deploy. Bila diminta alur pengolahan lengkap, sertakan juga skrip ETL, data sumber yang diizinkan dan audit dari arsip tim dengan struktur aslinya. |
| 6. Surat orisinalitas | Disiapkan terpisah oleh tim | Pastikan `ORISINALITAS_Daemon_InstitutTeknologiDel.pdf` ditandatangani ketua dan diketahui dosen pembimbing. Jangan masukkan ke repo publik. |

### Membuat PDF di Windows

1. Pasang atau pastikan ketersediaan Microsoft Word desktop dan Times New Roman. Berkas DOCX menetapkan Times New Roman, 12 pt, A4 dan spasi 1,5. Pratinjau PDF dari Linux memakai Liberation Serif. Folder `final` sengaja kosong sebelum ekspor.
2. Di akar proyek, jalankan `.\scripts\finalize.ps1` di PowerShell. Saat diminta, tempel URL HTTPS aplikasi yang sudah diuji. Skrip menggunakan Word untuk mengubah salinan dalam memori, memeriksa jumlah halaman, dan mengekspor dua PDF ke `competition/submission/final`. Tidak ada unggahan otomatis. Jika ada PDF lama, amankan di folder terpisah. Skrip ini perlu diuji di Windows.
3. Alternatif manual jika skrip tidak dapat dipakai, buka DOCX tautan, ganti seluruh paragraf peringatan draf dengan alamat HTTPS sebenarnya, gunakan Ctrl+K dan tempel URL yang sama. Simpan salinan, kemudian File → Save As → PDF. Lakukan ekspor untuk ringkasan. Hindari opsi cetak yang menghilangkan hyperlink.
4. Alternatif untuk membuat DOCX tautan secara terprogram, isi `dashboard_url` di `submission.json`, lalu jalankan `python scripts/documents.py` setelah instalasi dependensi opsional. Cadangkan setiap suntingan manual lebih dulu karena generator membuat ulang ringkasan. DOCX baru tanpa awalan DRAF tetap perlu diekspor dan diuji.
5. Buka PDF hasil akhir. Periksa font tertanam melalui properti font PDF, A4, ringkasan maksimal tiga halaman, tabel deklarasi lengkap, dan tidak ada teks draf. Klik URL pada PDF lalu uji dari sesi privat di perangkat lain. Jangan cukup menguji salinan URL dari clipboard.

### Pembagian tindakan yang disarankan

Ketua menyelesaikan pemeriksaan pendaftaran, publikasi dan tautan. Anggota meninjau angka ringkasan, video dan folder dataset. Lakukan pemeriksaan silang. Hanya simpan URL publik pada `submission.json`, tanpa kata sandi atau token. Nilai kosong menandai pekerjaan yang masih perlu dilakukan. Isian video_url, dataset_url dan source_url hanya berfungsi sebagai catatan tim.

## Audit pedoman dan penilaian

| Acuan | Bukti dan status |
|---|---|
| Hlm. 9 • Masalah, tujuan, relevansi 10% | Ringkasan aplikasi dan dokumen menjelaskan keputusan prioritas bidang pendidikan menengah. Tim memastikan karya asli, belum menjadi juara dan tidak diikutsertakan pada kompetisi sejenis selama penilaian. |
| Hlm. 9–10 • Kualitas data 15% | Tabel provinsi, sumber, periode, n, satu nilai kosong, lisensi peta, tanpa identitas siswa dan tanpa data sintetik dalam produk. |
| Hlm. 9–10 • Analisis 20% | Perbandingan nasional, kuartil, korelasi, penelaahan nilai ekstrem, uji tiga skenario dan normalisasi alternatif. Lihat `../../reports/eda/TEMUAN.md`. |
| Hlm. 9 • Fungsi 15% dan visualisasi 15% | Peta, batang, dua diagram sebar, grafik kontribusi, penanda paritas. Ada filter provinsi dan jenjang, sortir, ekspor serta uji bobot. Pengujian lokal tersedia. Akses publik masih perlu dibuktikan. |
| Hlm. 9 • Insight dan rekomendasi 15% | Tiga temuan di Ringkasan, profil provinsi dan rekomendasi berdasarkan pemicu. Dua tindakan khusus juga terdapat di halaman ketiga ringkasan proyek. |
| Hlm. 10–11 dan 16 • AI dan format | Tabel penggunaan AI memuat alat, tujuan dan bagian terkait. Tim perlu mengonfirmasi isinya, menambah alat lain bila digunakan dan memeriksa hasil ekspor Word. |
| Hlm. 11–12 • Kelengkapan | Enam item pada tabel pertama. Draf dan ZIP kerja tidak dikirim langsung sebagai pengganti PDF utama. |
| Hlm. 8 dan 13 • Presentasi dan penguasaan 10% | Latihan di `presentation/FINAL.md`. Nilai akhir 70% karya dan 30% final. |

## Pemeriksaan terakhir sebelum pengiriman

- [ ] Ketua memastikan [pendaftaran](https://forms.gle/sddtCfw1H6TkBo5o6) sudah sah. Dokumen administrasi tetap dipegang tim.
- [ ] Semua anggota meninjau angka, orisinalitas, sumber dan daftar penggunaan AI.
- [ ] PDF utama dapat diklik dan ringkasan memenuhi aturan. Video bisa diputar penuh.
- [ ] Juri dapat membuka dashboard, dataset, sumber kode dan video tanpa meminta izin.
- [ ] Tidak ada KTM, bukti pribadi, rahasia atau berkas draf pada repo publik.
- [ ] Cocokkan enam item dengan bidang yang tampil pada [formulir karya](https://forms.gle/JRfgFmwBh9vfLyWA8). Kedua alamat formulir ditranskripsi dari panduan. Status aktif formulir belum diuji.
- [ ] Ketua meninjau sekali lagi sebelum mengirim. Simpan tanda terima beserta waktu pengiriman dan versi karya. Pertahankan akses hingga pengumuman.
