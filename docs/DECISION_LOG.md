> Arsip persiapan V3. Untuk versi yang berjalan, lihat README.md di akar proyek, docs/METODE.md dan docs/qa. Keputusan terbaru ada di bagian akhir docs/DECISION_LOG.md.

# Keputusan
- 16 Des 2026: fokus APS usia 16–18; unit analisis provinsi. Tahun indikator bercampur dan harus diberi label.
- PDF BPS nasional Tabel 8 menggantikan transkripsi Tabel 7 yang belum didukung PDF lokal; semua 78 angka identik.
- Gender kini diterima sebagai konteks; satu nilai PT kosong dari sumber.
- Rapor hanya kategori dan perubahan, bukan angka skor.
- Jumlah guru hanya konteks tanpa penyebut jumlah siswa.
- Data tambahan tidak memblokir MVP. Opsional: jumlah siswa per jenjang dan periode identik; GeoJSON 38 provinsi terverifikasi untuk choropleth; populasi tepat 16–18 hanya jika ingin estimasi jumlah.
- Sistem Streamlit direncanakan, belum dibuat. Skor dan bobot adalah usulan, bukan hasil uji.
- Checkpoint 03: gunakan GeoJSON 38 provinsi yang diterima; dua geometri diperbaiki, 36 tidak diubah. Tolak join berdasarkan KODE_PROV asli yang berulang. Join berbasis nama kanonik.
- PDF SMA/SMK dan APK/APM belum terlampir; jangan menghalangi MVP, jangan menghitung rasio atau jumlah terdampak tanpa penyebut.
- Uji eksploratif tiga skenario menghasilkan tiga peringkat teratas yang stabil pada SMA dan SMK (Papua Pegunungan, Papua Tengah, Papua Selatan), tetapi peringkat lain berubah. Ini bukti awal, bukan validasi kebijakan.
- Keputusan desain: fokus storyline akses, retensi, konteks ekonomi; pertahankan Rapor/gender/total guru sebagai konteks. Fitur utama prioritas dan sensitivitas, bukan ML prediktif.

## C04 (16 Des 2026) — final data foundation
- Empat PDF ditambahkan; gunakan data analitik V3, baseline lama tetap untuk regresi. Skor yang ada tidak berubah.
- Rasio siswa/guru sah sebagai agregat, berdasarkan guru saja, bukan kepala sekolah dan guru. APK/APM administratif serta penduduk 2025 sebagai konteks, tidak digabung menjadi ATS atau prediksi.
- Ikhtisar hanya validasi silang, DKI plus Luar Negeri di publikasi APM dicatat sebagai selisih tepat, bukan diasumsikan penyebab yang belum dikonfirmasi.
- Tetapkan scope final dan hentikan mencari data baru, fokus kualitas produk. Admin di luar kerja Astra; template admin lama dihapus dan tidak ada KTM.
- Guidebook mengungguli spesifikasi. Wacana versi sebelumnya tanpa penyebut superseded.

## Versi aplikasi, 16 Desember 2026

Bagian ini menggantikan status rencana di atas. Python 3.12, Streamlit dan Plotly telah diterapkan. Peta memakai SVG yang dibangun langsung dari GeoJSON lokal. Pilihan ini menggantikan rancangan peta Plotly untuk mendukung interaksi klik, pembesaran dan penggunaan offline tanpa pengambilan basemap. Plotly digunakan pada kedua diagram sebar. Nama provinsi juga tersedia pada daftar pilihan. Elemen peta bersifat indikatif.

Streamlit mengirim satu tampilan HTML yang dibangun dari sumber dan data lokal. Komponen bersama dengan versi luring membuat filter dan geser bobot responsif tanpa permintaan server berulang. Browser tidak menyimpan profil siswa. Cache data menggunakan tanda perubahan berkas. Mulai ulang server setelah mengubah modul atau mengganti data. Ekspor CSV menyertakan perlindungan teks yang menyerupai rumus. Tidak ada masukan bebas pengguna yang dijadikan kode.

Skor memakai tiga ukuran yang lengkap. Angka guru hanya dipakai dengan penyebut dan cakupan sesuai. Kondisi ekonomi dimasukkan sebagai konteks dengan skenario berbobot nol sebagai pembanding. Kami menolak konversi APS 2026 dan populasi 2025 menjadi hitungan remaja putus sekolah. Angka publikasi putus sekolah tetap digunakan. Batas kelas peta adalah alat bantu visual, bukan standar resmi. Kami memeriksa ketahanan terhadap bobot dan skala alih-alih melatih model prediksi pada 38 unit.

Tim Daemon, Institut Teknologi Del digunakan sesuai konfirmasi. Data pribadi, berkas administrasi dan kredensial dikecualikan. Publikasi, URL, ekspor Times New Roman dan pengiriman menunggu tindakan tim. Catatan pengujian baseline tetap menjadi arsip, sedangkan laporan terkini tersedia di docs/qa.
