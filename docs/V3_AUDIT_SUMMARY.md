> Arsip persiapan V3. Untuk versi yang berjalan, lihat README.md di akar proyek, docs/METODE.md dan docs/qa. Keputusan terbaru ada di bagian akhir docs/DECISION_LOG.md.

# Audit V3 — 16 Desember 2026
**Data ready. Build/deploy/submit not yet done.**
- 8 workbook sumber, 1 PDF BPS kemiskinan dan infografik, 4 PDF Kemendikdasmen pendidikan, sumber peta dan lisensi, guidebook.
- Kompilasi 38 provinsi × 75 kolom (74 metrik/fitur, termasuk duplikasi guru yang disengaja untuk provenance, bukan 74 variabel independen). Satu null sumber: rasio APM gender PT Papua Selatan; semua kolom core lengkap.
- 38 feature geometri, 38 key unik, dua perbaikan dari audit sebelumnya (Papua Barat dan Maluku); batas pihak ketiga bukan resmi bersertifikat.
- 76/76 teacher counts cocok XLSX; 400/400 sel Ikhtisar cocok; jumlah nasional dan komponen, APK/APM pembulatan, cakupan DKI/Luar Negeri valid. Persentase dropout tetap dari XLSX karena denominator belum dapat dipastikan identik dengan snapshot PDF.
- 25/25 unittest PASS pada Python 3.12.16. Test baseline data+map 15, tambahan 10. Data pipeline dijalankan ulang; skenario prioritas dihitung ulang. Hasil detail docs/validation.txt, docs/test_results.txt, reports/preliminary_priority_scenarios.csv.
- 23/38 provinsi di bawah APS nasional 16–18 77,91%; gap antara APS nasional 13–15 dan 16–18 18,46 pp. APS Papua Tengah 44,69%; DI Yogyakarta 92,67%; gap 47,98 pp. Tidak sedang sekolah bukan sinonim putus sekolah.
- Penduduk usia 16–18 Dukcapil tahun 2025: 13.743.669; APM SM sederajat administratif 71,56%, APK 96,87%. Tidak boleh digabung dengan BPS APS untuk menghitung ATS. Jawa Barat (2.344.224 penduduk 16–18; APS 75,89%) contoh skala vs urgensi, bukan estimasi anak tidak sekolah.
- 38 provinsi (tanpa Luar Negeri): siswa SMA 5.437.351 / guru saja 348.983 = 15,58; siswa SMK 5.079.225 / guru saja 330.043 = 15,39. Agregat bukan standar kebutuhan guru.
- Sumber lokal dibaca dan dicocokkan; tidak menjamin portal unduhan eksternal masih aktif. Tidak ada data sintetis atau KTM. 
- App masih kerangka. Testing UI, runtime, deployment, PDF submission, video, dan submit dilakukan pada tahap implementasi Astra + tim. Guidebook menetapkan deadline 16 Des 2026 23.59 WIB.
