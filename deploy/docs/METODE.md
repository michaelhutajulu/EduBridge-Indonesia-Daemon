# Cara kami menyusun prioritas kajian

## Pertanyaan keputusan

Dinas dapat memulai dari dua pertanyaan berbeda. Di mana partisipasi paling rendah? Di mana dukungan agar siswa tetap bersekolah perlu ditelaah bersama hambatan akses? Kami memisahkan pertanyaan tentang skala penduduk karena provinsi besar bisa memiliki banyak pengguna layanan meskipun APS mendekati nasional.

Kami memadankan nama baku 38 provinsi, satu baris per wilayah. Kode raw peta 91 dan 92 berulang di wilayah Papua. Kami memisahkan baris Indonesia dan Luar Negeri. Tabel analisis berisi 75 kolom termasuk kunci, angka pemeriksaan silang dan hasil hitung. Satu nilai rasio APM perguruan tinggi Papua Selatan kosong sesuai sumber. Ketiga indikator skor lengkap. Semua hasil bersifat lintas wilayah. Kami tidak menyusun tren dari periode yang berbeda.

## Sumber, cakupan, dan pemeriksaan

| Ukuran | Acuan | Cara membaca |
|---|---|---|
| APS, RLS 15+, rasio gender APM | BPS 2026 | APS mengukur yang sedang bersekolah pada jenjang apa pun. Rasio APM perempuan per laki-laki dikali 100 memiliki titik paritas 100. |
| Putus sekolah | Kemendikdasmen TA 2025/2026, per jenjang dan status | Gunakan persentase publikasi. Penyebut SMA dan SMK berbeda. Angka absolut pada Statistik Pendidikan tidak digunakan untuk merekonstruksi persentase. |
| Penduduk miskin | BPS Maret 2026, Tabel 8 hlm. 11, total perkotaan dan perdesaan | Persentase semua penduduk. Dua periode × 39 baris diperiksa terhadap PDF. |
| Populasi, APM dan APK SM sederajat | Dukcapil 2025, Dapodik dan EMIS per 30 November 2025 | APM menghitung peserta berusia tepat, APK seluruh usia. APK dapat di atas 100%. Cakupan SM sederajat lebih luas dari statistik khusus SMA dan SMK. |
| Siswa, sekolah, guru | Statistik SMA dan SMK TA 2025/2026 | Pembanding dalam negeri menggunakan total siswa dibagi total guru saja. SMA 5.437.351 / 348.983 dan SMK 5.079.225 / 330.043. |
| Literasi dan numerasi | Rapor Pendidikan 2025, A.1 dan A.2 | Label dan perubahan asli per jenjang. Tidak dikonversi menjadi angka. |

Kami mencocokkan 76 hitungan guru dan 400 nilai Ikhtisar. Di DKI Jakarta, jumlah siswa pada tabel APK/APM melebihi statistik jenjang tepat sebesar hitungan Luar Negeri, yakni 1.149 SMA dan 243 SMK. Kedua seri dipertahankan karena penyebab administratifnya tidak dapat dipastikan. Lihat `data/external/education/README.md` dan `docs/DATA_SOURCES.md` untuk nomor tabel, halaman, serta batasan.

## Perhitungan yang dapat ditelusuri

1. Hitung kesenjangan akses sebagai 100 dikurangi APS 16–18. Ambil tingkat putus sekolah pada satu jenjang dan tingkat kemiskinan Maret 2026. Makin tinggi nilai tiap komponen, makin besar perhatian yang diusulkan.
2. Untuk tiap komponen gunakan `N(x) = 100 × (x − minimum) / (maksimum − minimum)` pada seluruh 38 provinsi. Bila rentang nol, kontribusinya nol untuk semua provinsi. Nilai inti hilang memicu galat. Filter tampilan tidak mengubah skala.
3. Jumlahkan `wᵢ × N(xᵢ) / 100`. Bobot berupa persen nonnegatif dengan total 100. Antarmuka menerima bilangan bulat. Urutkan skor dari besar ke kecil pada 10 desimal. Nilai seri berbagi posisi minimum, misalnya 1, 1, 3. Urutan alfabet hanya untuk tampilan. Pembulatan tampilan dapat menghasilkan selisih 0,01 poin saat kontribusi dijumlahkan.
4. Bandingkan bobot dasar 60/25/15, fokus akses 80/20/0 dan fokus retensi 40/40/20. Urutan bobot selalu akses, putus sekolah, kemiskinan. Kami menempatkan akses sebagai perhatian utama dan membatasi peran konteks ekonomi. Bobot ini pilihan analitis yang bisa diganti pengguna. Nilai Δ adalah peringkat aktif dikurangi dasar sehingga nilai negatif berarti lebih awal.
5. Uji ketahanan terpisah memakai `100 × (peringkat rata-rata menaik − 1) / 37` per komponen pada bobot dasar. Persentil mengurangi pengaruh jarak ekstrem tetapi menyamakan jarak antartingkat. Empat dari lima provinsi teratas bertahan pada setiap jenjang. Hasil ini tidak membuktikan efektivitas program.

Contoh yang dapat diperiksa di Pusat Prioritas untuk SMA adalah Papua Pegunungan. APS 51,37% memberi kesenjangan 48,63%. Putus sekolah 1,329% dan kemiskinan 26,34%. Setelah penskalaan, komponen akses menyumbang sekitar 51,65 poin, retensi 25,00 dan kemiskinan 12,74. Skor dari nilai sebelum pembulatan adalah 89,38. Papua Tengah memiliki APS lebih rendah tetapi putus sekolah SMA 0,040%. Dua wilayah ini memerlukan pertanyaan lapangan yang berbeda.

## Kekuatan dan batas bukti

Kami memakai median seluruh provinsi untuk skala penduduk dan ambang telaah retensi. Garis APS menggunakan angka resmi BPS 77,91%. Korelasi Spearman memberi bobot sama kepada setiap provinsi dengan peringkat rata-rata untuk nilai seri. Untuk kurang dari tiga pasangan atau variabel konstan, antarmuka tidak memberi koefisien. Pilihan wilayah mengubah koefisien eksplorasi dan jumlah pengamatan. Peringkat prioritas tetap dihitung secara nasional.

Korelasi kemiskinan dengan putus sekolah SMK adalah 0,652. Jika dua wilayah dengan APS paling rendah dikeluarkan dalam pemeriksaan terpisah, hasilnya 0,618. Kami tetap menggunakan seluruh wilayah dalam skor. Dua variabel berkorelasi dapat memberi bobot ganda pada konteks yang beririsan. Karena itu skenario akses mematikan bobot kemiskinan. Min–maks sensitif terhadap ekstrem. Perbedaan kecil perlu dibaca hati-hati karena galat baku APS tidak tersedia dalam berkas. Unit analisis agregat dan 38 observasi tidak mendukung kesimpulan sebab, prediksi individu atau penetapan alokasi.

## Dari bukti ke tindakan

| Pemicu | Pertanyaan, pelaksana dan tindak lanjut | Pemantauan |
|---|---|---|
| APS di bawah nasional | Dinas dan desa memeriksa status kelulusan serta ongkos dan waktu tempuh. | Cakupan verifikasi dan APS berikutnya |
| Kondisi di atas dan populasi di atas median | Perencana memetakan kecamatan yang belum terjangkau serta daya tampung. | Cakupan pemetaan kebutuhan |
| Putus sekolah di atas median jenjang | Kepala sekolah dan guru BK memeriksa absensi dan alasan keluar menurut status sekolah. | Cakupan tindak lanjut dan angka putus sekolah |
| Kemiskinan di atas nasional | Dinas sosial memeriksa jangkauan bantuan dan kelayakan secara individual. | Cakupan bantuan pada keluarga yang memenuhi syarat |
| Rasio siswa per guru di atas median | Dinas membandingkan distribusi mata pelajaran dan rombongan belajar. | Sebaran beban mengajar |
| Rapor berkategori Kurang | Guru dan pengawas memeriksa kompetensi melalui asesmen formatif. | Hasil instrumen sebanding antarperiode |

Jika semua pemicu tidak terpenuhi, kami menyarankan pemeriksaan ketimpangan di dalam provinsi. Saran memerlukan data lapangan dan perlindungan privasi. EduBridge hanya memuat data agregat dan tidak menetapkan penerima bantuan.
