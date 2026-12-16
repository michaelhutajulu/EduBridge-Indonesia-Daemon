# EduBridge Indonesia — Sumber dan batasan data
Tanggal audit: 16 Desember 2026.

## Input asli (8 XLSX; nama dan SHA-256 di input_inventory.csv)
- BPS APS provinsi dan kelompok umur, 2026: https://www.bps.go.id/id/statistics-table/2/MjIxMSMy/angka-partisipasi-sekolah
- BPS Rata-rata Lama Sekolah penduduk umur 15+ menurut provinsi, 2026: lihat workbook asli dalam data/raw; gunakan judul tabel untuk pencarian katalog BPS (www.bps.go.id).
- Kemendikdasmen: tiga workbook angka putus sekolah SD, SMP, SMA/SMK tahun ajaran 2025/2026. Nama file hash 72599 (SD), 7a721 (SMP), 3d85 (SMA/SMK). Sheet Metadata menjelaskan numerator/denominator x 100. Sumber:
  - https://data.go.id/dataset/dataset/persentase-angka-putus-sekolah-siswa-sekolah-dasar-2025-indonesia
  - https://data.go.id/dataset/dataset/persentase-angka-putus-sekolah-siswa-sekolah-menengah-pertama-smp-atau-sederajat-2025-indonesia
  - https://data.go.id/dataset/dataset/persentase-angka-putus-sekolah-siswa-sekolah-menengah-atas-sma-sekolah-menengah-kejuruan-smk-at
- Kemendikdasmen jumlah guru per jenjang tahun ajaran 2025/2026: https://data.kemendikdasmen.go.id/dataset/p/prioritas-data/jumlah-guru-per-jenjang-pendidikan-2025
- Rapor Pendidikan data 2025, pembaruan 8 Juni 2026: https://data.kemendikdasmen.go.id/dataset/p/rapor-pendidikanindonesia/data-rapor-pendidikan-indonesia-2025

- BPS rasio APM perempuan/laki-laki menurut provinsi dan jenjang pendidikan 2026: https://www.bps.go.id/id/statistics-table/2/MTQ1NSMy/rasio-angka-partisipasi-murni-apm-perempuan-laki-laki-menurut-provinsi.html

## Data kemiskinan eksternal
Sumber primer: PDF BPS Profil Kemiskinan di Indonesia, Maret 2026, BRS No. 80/08/Th. XXIX, 5 Agustus 2026, Tabel 8, halaman 11. PDF dan infografik asli tersedia di data/external/sources/. Script extract_poverty.py membaca langsung dua kolom Total (Sep 2025, Mar 2026). 38 provinsi + Indonesia, 78 angka; semua angka cocok dengan transkripsi alternatif Tabel 7 pada foundation sebelumnya. PDF nasional menggantikan transkripsi sebelumnya. Infografik hanya pendukung narasi nasional, bukan sumber nilai provinsi.
Halaman rilis: https://www.bps.go.id/id/pressrelease/2026/08/05/2594/persentase-penduduk-miskin-maret-2026-turun-menjadi-8-07-persen-.html

## Interpretasi
- APS 2026: persentase penduduk pada kelompok usia bersangkutan yang sedang bersekolah. Komplementer 100-APS bukan otomatis angka putus sekolah; dapat mencakup mereka yang telah menyelesaikan pendidikan atau belum pernah bersekolah. Selisih dua kelompok umur bukan angka transisi kohor.
- RLS 15+: tahun pendidikan penduduk usia 15 tahun ke atas; bukan RLS IPM usia 25+.
- Putus sekolah: persentase siswa pada jenjang bersangkutan, bukan persentase seluruh remaja. Jangan menjumlahkan atau merata-ratakan SMA/SMK untuk menghitung angka gabungan tanpa denominasi peserta didik.
- Jumlah guru: jumlah absolut; rasio siswa/guru dihitung dari pasangan siswa dan guru saja dalam PDF statistik 2025/2026. Rasio agregat tidak mengukur kekurangan guru. Tidak dimasukkan ke indeks prioritas.
- Rapor: label Baik/Sedang/Kurang dan arah perubahan; jangan menganggap label sebagai nilai numerik atau besaran perubahan. SMA Umum dan SMK Umum, seluruh status, level provinsi (Kabupaten/Kota = '-'), indikator A.1 dan A.2.
- Kemiskinan: persentase penduduk, bukan persentase remaja miskin; konteks ekologis, tidak membuktikan sebab-akibat.
- Data memiliki periode 2025, 2025/2026, dan 2026; labelkan periode per indikator. Tidak boleh disebut seluruh dataset tahun 2026 atau longitudinal.
- Integrasi menggunakan nama provinsi yang dinormalisasi, bukan kode silang instansi. Nasional dipisahkan; Luar Negeri tidak dimasukkan.
- Korelasi Spearman eksploratif, n=38 wilayah, tidak membuktikan kausalitas dan bukan bukti hubungan individu.

- Rasio APM perempuan/laki-laki: APM perempuan dibanding APM laki-laki ×100; 100 adalah kesetaraan rasio. Nilai di atas 100 valid, tidak mengindikasikan partisipasi absolut 100%. Papua Selatan perguruan tinggi bertanda "-", dipertahankan kosong; bukan nol. Rasio SMA/sederajat sebagai konteks, bukan komponen skor utama.

## Checkpoint 03 — peta
GeoJSON pihak ketiga yang disediakan pengguna; lihat docs/GEO_AUDIT.md untuk commit, lisensi, perbaikan, join dan keterbatasan. Checkpoint 04: empat PDF pendidikan telah diterima dan diintegrasikan. Lihat data/external/education/README.md dan docs/education_inventory.csv; rasio siswa/guru menggunakan penyebut guru saja dari tabel primer. Tidak ada estimasi jumlah remaja tidak sekolah.
