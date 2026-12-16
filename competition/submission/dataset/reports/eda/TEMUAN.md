# Pemerataan pendidikan menengah
Kami membandingkan 38 provinsi. Dari 75 kolom termasuk kunci, 1 sel hilang pada rasio gender pendidikan tinggi. Sel ini dibiarkan kosong. Lihat descriptive.csv untuk jumlah valid dan kuartil. Daftar tukey_flags.csv menandai nilai di luar Q1 − 1,5 IQR atau Q3 + 1,5 IQR pada sembilan variabel pokok. Semua tetap dipakai.

## Akses, skala layanan, dan retensi
APS BPS 2026 usia 13–15 sebesar 96,37% dan usia 16–18 sebesar 77,91%, berbeda 18,46 poin persentase. Dua kelompok usia tidak mewakili perjalanan siswa yang sama. Komplemen APS juga mencakup yang sudah menyelesaikan sekolah.

APS Papua Tengah 44,69% dan DI Yogyakarta 92,67% berselisih 47,98 poin. 23 provinsi di bawah nasional, 12 di antaranya berpopulasi 16–18 di atas median 185.894,5 jiwa. Jawa Barat menampung 2.344.224 remaja usia itu pada 2025, dengan APS 75,89% pada 2026. Lihat scale.csv. Populasi Dukcapil dan APS berbeda tahun serta kerangka. Kami tidak menghitung jumlah anak tidak sekolah.

## Kepekaan hubungan
Pada 38 provinsi, korelasi peringkat kemiskinan Maret 2026 dengan APS sebesar -0,354 dan dengan putus sekolah SMK 2025/2026 sebesar 0,652. Sebagai pemeriksaan pengaruh dua APS terendah (PAPUA TENGAH, PAPUA PEGUNUNGAN), korelasi pada 36 provinsi lainnya menjadi -0,241 dan 0,618. Ini pemeriksaan eksploratif, bukan penghapusan data dalam skor. Hubungan antarwilayah tidak mengidentifikasi penyebab atau kondisi individu. Setiap provinsi berbobot sama. Ketidakpastian survei tidak tersedia dalam berkas, jadi perbedaan kecil perlu dibaca hati-hati.

## Prioritas kajian
Tiga komponen memakai min–maks seluruh wilayah. Kami menguji bobot dasar 60/25/15, fokus akses 80/20/0, dan fokus retensi 40/40/20. Normalisasi alternatif menggunakan 100 × (peringkat rata-rata menaik − 1) / 37 dan bobot dasar. Nilai konstan diberi nol. Nilai seri pada skor menggunakan posisi minimum. Kolom delta pada berkas stabilitas adalah posisi skenario dikurangi posisi dasar. Nilai negatif berarti urutan lebih awal. Semua 228 peringkat cocok dengan referensi V3.

### SMA
Wilayah yang selalu masuk lima besar: PAPUA PEGUNUNGAN, PAPUA TENGAH, PAPUA SELATAN, GORONTALO. Rentang terbesar di PAPUA, dari 8 hingga 31. Dengan persentil, 4 dari lima wilayah dasar bertahan. Lihat stability_SMA.csv serta scores.csv untuk nilai mentah, skala dan kontribusi per komponen.

### SMK
Wilayah yang selalu masuk lima besar: PAPUA PEGUNUNGAN, PAPUA TENGAH, PAPUA SELATAN, GORONTALO. Rentang terbesar di PAPUA, dari 6 hingga 27. Dengan persentil, 4 dari lima wilayah dasar bertahan. Lihat stability_SMK.csv serta scores.csv untuk nilai mentah, skala dan kontribusi per komponen.

## Implikasi
Untuk Papua Pegunungan, dinas dan sekolah dapat memverifikasi alasan siswa keluar menurut status sekolah dan memantau retensi. Untuk Papua Tengah, telusuri jangkauan layanan, biaya perjalanan dan status kelulusan sebelum memilih program. Pantau APS berikutnya dan proporsi kasus terverifikasi. Di Jawa Barat, perencana dapat menguji jangkauan layanan per kecamatan karena skala penduduk. Data ini tidak menetapkan sasaran anggaran.

Akses, retensi, dan kemiskinan dapat mengandung informasi yang sama. Skor peka terhadap bobot dan nilai ekstrem. Gunakan pemeriksaan lapangan sebelum membuat keputusan. Definisi, periode dan sumber terperinci terdapat di docs/DATA_DICTIONARY.md dan docs/DATA_SOURCES.md dari akar proyek.