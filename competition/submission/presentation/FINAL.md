# Latihan final EduBridge Indonesia

Sesuai guidebook hlm. 8, tujuh tim dengan nilai substansi tertinggi maju. Bila lolos, ikuti technical meeting 19 Desember 2026, final melalui Zoom pada 20 Desember, dan acara puncak pada 22 Desember. Seluruh finalis perlu hadir sesuai arahan panitia. Presentasi 5 menit, demo 3 menit, tanya jawab 5 menit. Usulan peran berikut bisa dipertukarkan. Ketua membawa persoalan dan keputusan, anggota memegang kendali aplikasi dan menjelaskan metode.

## Alur presentasi lima menit

### 00.00–00.45 • Persoalan keputusan • Ketua

**Visual** • Tampilkan peta pada `docs/qa/01_nasional.png`.

“Jika dinas pendidikan hanya punya waktu meninjau dua wilayah bulan depan, wilayah mana yang sebaiknya didatangi dan apa yang perlu ditanyakan? Angka nasional membantu kita memahami skala masalah. Namun angka itu belum memberi tahu apa yang perlu diperiksa di sekolah atau desa. Kami merancang EduBridge agar perencana dapat membandingkan akses, retensi dan skala penduduk dengan ukuran yang tepat.”

### 00.45–01.35 • Bukti dan batas cakupan • Anggota

**Visual** • Tampilkan APS nasional dan bandingkan dua kelompok usia.

“Kami memadankan 38 provinsi menggunakan nama baku. Beberapa kode peta di wilayah Papua berulang, sehingga kami memeriksa satu per satu kesesuaian kunci dan geometri. BPS mencatat APS usia 13–15 sebesar 96,37% dan usia 16–18 sebesar 77,91%. Selisihnya 18,46 poin persentase. Dua kelompok itu berisi orang yang berbeda. Kami menggunakan data putus sekolah tersendiri untuk mengkaji retensi dan membedakan SMA dari SMK.”

### 01.35–02.25 • Besarnya persoalan dan jangkauan layanan • Ketua

**Visual** • Buka `docs/qa/02_eksplorasi.png`. Tunjukkan posisi Jawa Barat.

“Dua puluh tiga provinsi berada di bawah APS nasional. Dua belas di antaranya juga memiliki penduduk usia 16–18 di atas median provinsi. Sebagai contoh, Jawa Barat memiliki APS 75,89% pada 2026 dan lebih dari 2,34 juta penduduk usia tersebut pada 2025. Dinas dapat memulai dari pemetaan daya tampung dan waktu tempuh per kecamatan. Kami tidak mengalikan kedua ukuran itu untuk menaksir jumlah anak di luar sekolah karena periode dan kerangkanya berbeda.”

### 02.25–03.25 • Mengapa wilayah yang dipilih bisa berbeda • Anggota

**Visual** • Buka kontribusi skor pada `docs/qa/04_prioritas.png`.

“APS paling rendah ada di Papua Tengah, 44,69%. Tetapi putus sekolah SMA di Papua Pegunungan mencapai 1,329%, dibanding 0,040% di Papua Tengah. Kami menyetarakan skala tiap komponen dengan nilai minimum dan maksimum 38 provinsi. Untuk pertanyaan yang mengutamakan akses, kami memilih bobot 60% pada kesenjangan akses, 25% pada putus sekolah dan 15% pada kemiskinan. Papua Pegunungan berada pada urutan pertama dengan skor 89,38. Dinas dapat memeriksa berapa poin yang berasal dari setiap indikator.”

### 03.25–04.15 • Menguji asumsi • Anggota

**Visual** • Tampilkan tiga baris tabel peringkat di halaman 2 ringkasan.

“Peringkat suatu daerah bisa berubah saat pertanyaan kebijakan berubah. Pada SMA, Provinsi Papua berpindah dari urutan 31 ketika akses paling ditekankan ke urutan 8 ketika retensi mendapat bobot lebih besar. Papua Pegunungan, Papua Tengah, Papua Selatan dan Gorontalo selalu masuk lima besar pada tiga skenario untuk kedua jenjang. Ketika kami mengganti min–maks dengan persentil pada bobot dasar, empat dari lima wilayah teratas tetap bertahan di tiap jenjang. Hal ini memberi alasan untuk memeriksa wilayah yang konsisten sekaligus menjelaskan ketidakpastian urutan.”

### 04.15–05.00 • Tindakan dan pengukuran • Ketua

**Visual** • Tampilkan rekomendasi pada profil yang dipilih.

“Di Papua Tengah, kami menyarankan dinas dan desa memeriksa status kelulusan, biaya dan waktu tempuh. Ukur dulu proporsi kasus yang sudah diverifikasi. Di Papua Pegunungan, kepala sekolah dan guru BK dapat memeriksa catatan absensi dan alasan keluar menurut jenjang serta status sekolah. Pantau tindak lanjut dan perubahan angka putus sekolah. Sekarang kami akan memperlihatkan bagaimana pengguna dapat menguji sendiri alasan pemilihan wilayah tersebut.”

## Demo langsung tiga menit

Gunakan `../video/NASKAH.md` sebagai naskah per sepuluh detik. Buka halaman yang sudah termuat. Jangan habiskan waktu di layar instalasi atau login.

| Waktu | Aksi nyata | Titik penekanan |
|---|---|---|
| 00.00–00.40 | Ringkasan → Papua Tengah → gulir ke grafik usia → ganti peta ke putus sekolah SMK | APS dan putus sekolah memiliki populasi acuan berbeda. |
| 00.40–01.10 | Eksplorasi → sorot Jawa Barat → pilih SMK | Pisahkan skala penduduk dari persentase. Korelasi kemiskinan dan putus sekolah SMK 0,652 untuk 38 provinsi. |
| 01.10–01.30 | Wilayah → Kosongkan → cari Papua → pilih enam provinsi → Terapkan | n berubah, acuan nasional tetap. |
| 01.30–02.00 | Profil → Papua Pegunungan → bandingkan dengan Papua Tengah → gulir ke tindakan | Verifikasi hambatan akses dan retensi memerlukan langkah berbeda. |
| 02.00–02.20 | Uji prioritas → periksa bobot dasar dan kontribusi SMK | 89,38 di Papua Pegunungan, tanpa janji dampak. |
| 02.20–03.00 | SMA → Papua → Dasar → Fokus akses → Fokus retensi → Unduh peringkat | Sorot 16, 31, 8 dan simpulkan empat provinsi stabil dalam lima besar. |

Jika jaringan terputus, buka salinan lokal EduBridge.html. Siapkan rekaman bertakarir dan tangkapan layar sebagai cadangan. Matikan notifikasi sebelum berbagi layar. Latihan sebaiknya memakai stopwatch dan satu operator agar perpindahan lancar.

## Tanya jawab lima menit

Pilih jawaban yang langsung menanggapi juri. Sisakan waktu untuk menunjukkan angka di aplikasi.

1. **Mengapa tidak menggunakan satu angka anak putus sekolah?** APS mencakup sekolah di jenjang apa pun. Komplemennya termasuk sebagian yang telah lulus atau belum pernah bersekolah. Putus sekolah mengacu pada siswa di jenjang tertentu. Data agregat tidak mengikuti individu.
2. **Apa perbedaan APS, APM dan APK?** APS melihat usia tanpa membatasi jenjang. APM membandingkan siswa yang tepat usia dan jenjang dengan penduduk usia acuan. APK menghitung semua usia di jenjang itu sehingga bisa melebihi 100%.
3. **Mengapa bobot ini dapat dipercaya?** Bobot menyatakan tujuan kajian. Kami menampilkan kontribusi, tiga alternatif dan pengaturan manual sehingga pengguna dapat menguji pilihan. Untuk penggunaan kebijakan, kami perlu menyepakati bobot bersama dinas dan mengujinya terhadap hasil lapangan.
4. **Bagaimana bila min–maks terpengaruh nilai ekstrem?** Nilai ekstrem bisa memampatkan skor wilayah lain. Kami mempertahankan data asli, menunjukkan aturan Tukey dan membandingkan hasil dengan persentil. Keanggotaan lima besar tidak sepenuhnya tetap.
5. **Apakah kemiskinan menyebabkan putus sekolah?** Koefisien 0,652 untuk SMK menggambarkan urutan antarwilayah. Pada 36 provinsi setelah pemeriksaan tanpa dua APS terendah nilainya 0,618. Kami tidak mengamati penyebab pada siswa. Kemiskinan dan retensi juga mungkin menangkap informasi yang beririsan.
6. **Mengapa tidak memakai pembelajaran mesin?** Hanya tersedia 38 unit lintas wilayah, tanpa sasaran prediksi independen atau deret waktu sebanding. Kami memilih skor transparan yang dapat diaudit.
7. **Mengapa seluruh 38 provinsi tetap dipakai ketika saya memilih satu?** Skala dan peringkat nasional harus tetap dapat dibandingkan. Filter eksplorasi mengubah statistik kelompok, sedangkan penyaringan tabel peringkat hanya membatasi baris tampil.
8. **Bagaimana mencegah salah gabung data?** Kami memeriksa 38 nama unik, jumlah baris sebelum dan sesudah gabung, 76 pasangan guru dan 400 nilai Ikhtisar. Kode 91 dan 92 berulang di sumber peta. Dua geometri diperbaiki. Peta menunjukkan gambaran wilayah dan tidak bersifat legal.
9. **Apakah rasio siswa per guru berarti kekurangan guru?** Kami membagi siswa dengan guru saja. Pembanding adalah jumlah siswa dibagi jumlah guru dalam 38 provinsi. Untuk penempatan guru diperlukan distribusi kelas, jam dan mata pelajaran.
10. **Mengapa data DKI berbeda?** Selisih dua tabel pada DKI tepat sama dengan jumlah siswa Luar Negeri. Kami mempertahankan cakupan masing-masing sumber dan tidak menyimpulkan penyebab tanpa keterangan resmi.
11. **Sejauh mana bantuan AI?** Kami menggunakan ChatGPT untuk perumusan masalah, pengolahan dan pemeriksaan data, kode, pengujian, visualisasi, penyuntingan serta persiapan demo. Sumber, rumus, skrip dan hasil pemeriksaan tersedia untuk diaudit. Skor saat aplikasi berjalan dihitung dengan rumus deterministik.
12. **Apa bukti keberhasilan kebijakannya?** Saat ini bukti mencakup konsistensi perhitungan dan uji kepekaan. Dampak program perlu diuji dengan ukuran awal dan tindak lanjut yang sebanding. Langkah awal adalah mengukur cakupan pemeriksaan kasus kemudian memantau APS dan retensi pada periode berikutnya.
