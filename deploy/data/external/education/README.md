# Empat publikasi tambahan Kemendikdasmen 2025/2026
Sumber primer: PDF asli dari pengguna, nama file dan SHA-256 di docs/education_inventory.csv. Katalog resmi: https://data.kemendikdasmen.go.id/ (gunakan judul publikasi; URL unduh individual tidak diklaim telah diverifikasi online). PDF asli adalah bukti sumber, bukan link unduhan sementara.
| Publikasi | Tabel / halaman PDF (nomor cetak) | Pemakaian |
|---|---|---|
| Statistik SMA 2025/2026 | 1.1.2 p23 (4), p26 (7); 1.10.2 p122 (103) | siswa, sekolah, putus sekolah absolut, lulus, sarana, guru saja |
| Statistik SMK 2025/2026 | 1.1.2 p25 (4), p28 (7); 1.10.2 p132 (111) | idem untuk SMK |
| APK dan APM PAUD, SD, SMP, SM 2025/2026 | p5 (ii), tabel SM sederajat p12 (4) | jumlah penduduk usia 16–18 Dukcapil 2025; peserta didik semua umur dan umur 16–18; APK/APM administratif |
| Ikhtisar Data Pendidikan 2025/2026 | Tabel 5 p26 (10), Tabel 6 p28 (12) | validasi silang lima hitungan SMA/SMK, bukan dataset tambahan ganda |
Ekstraksi otomatis pypdf dengan mode layout untuk Statistik SMA/SMK dan APK/APM. Teks halaman Ikhtisar diekstrak dengan Poppler pdftotext -layout karena pypdf tidak mengenali seluruh tabel; arsip di extracted/. Perintah reproduksi: pdftotext -f 26 -l 26 -layout <PDF Ikhtisar> <extracted/ikhtisar_pdf_page_26.txt> dan sama untuk 28. Pengecekan visual empat halaman utama dilakukan. Angka dengan ribuan titik, desimal koma; dash hitungan dikonversi nol pada tabel hitungan (divalidasi terhadap total dan komponen sumber). Tidak berlaku untuk dash rasio gender BPS.
## Temuan audit
- 76/76 hitungan guru saja cocok workbook guru (bukan kepala sekolah + guru).
- 400/400 sel pada tabel Ikhtisar p26/p28 (38 provinsi + Luar Negeri + Indonesia) cocok tabel Statistik SMA/SMK.
- Semua penjumlahan nasional dan komponen dari tabel terpilih lulus, APK/APM cocok penghitungan hingga pembulatan 2 desimal. APK boleh >100.
- Jumlah siswa SMA/SMK pada tabel APK/APM sama dengan tabel statistik di 37 provinsi, DKI berbeda tepat sejumlah Luar Negeri (+1.149 SMA, +243 SMK). Perlakukan ini sebagai perbedaan cakupan yang terdeteksi; jangan mengubah angka publikasi atau mengklaim penyebab administratif tanpa keterangan resmi. Gunakan tabel statistik khusus untuk rasio siswa/guru.
- Tingkat putus sekolah workbook resmi tidak persis sama dengan jumlah putus sekolah tabel statistik / jumlah siswa snapshot. Jangan mengganti persentase publikasi, merata-ratakan antartipe, atau menyebut jumlah siswa snapshot sebagai denominator persentase yang pasti. Simpan kedua metrik terpisah.
- APM administratif bukan APS Susenas. Dapodik/EMIS diverifikasi 30 Nov 2025; penduduk dari Dukcapil tahun kalender 2025 (p5). APM memiliki rentang usia sesuai jenjang, APS mencakup sekolah pada semua jenjang. Jangan mengalikan APS BPS 2026 dengan penduduk Dukcapil 2025. Jangan mengartikan 100 − APM sebagai anak tidak bersekolah atau selisih sebagai headcount ATS. Data administratif bukan data individu yang tertaut.
- Rasio siswa per guru = siswa / guru saja, agregat provinsi. Bukan ukuran kelas, beban kerja tiap guru, kecukupan atau standar kebutuhan guru. Gunakan sebagai konteks. Untuk benchmark 38 provinsi gunakan SUM(siswa)/SUM(guru), bukan rata-rata rasio.
- Statistik SMA/SMK: gunakan definisi cakupan publikasi; bukan otomatis termasuk semua MA/Paket C. Data APK/APM SM sederajat mencakup lebih luas.
