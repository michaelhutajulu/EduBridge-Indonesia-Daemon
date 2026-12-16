# Kamus data
| Kolom / pola | Arti | Unit | Periode |
|---|---|---|---|
| province | Nama provinsi dinormalisasi; Indonesia hanya benchmark | teks | - |
| aps_7_12_pct, aps_13_15_pct, aps_16_18_pct, aps_19_23_pct | APS per kelompok umur | persen | 2026 |
| rls_15plus_years | Rata-rata lama sekolah penduduk 15+ | tahun | 2026 |
| dropout_sd_pct, dropout_smp_pct, dropout_sma_pct, dropout_smk_pct | Persentase putus sekolah sesuai jenjang | persen | TA 2025/2026 |
| dropout_sma_negeri_pct, dropout_sma_swasta_pct, dropout_smk_negeri_pct, dropout_smk_swasta_pct | Putus sekolah menurut jenjang/status | persen | TA 2025/2026 |
| guru_sd_count, guru_smp_count, guru_sma_count, guru_smk_count | Jumlah guru per jenjang | orang | TA 2025/2026 |
| poverty_mar_2026_pct, poverty_sep_2025_pct | Persentase penduduk miskin total perkotaan+perdesaan | persen | Mar 2026, Sep 2025 |
| apm_gender_ratio_sd, apm_gender_ratio_smp, apm_gender_ratio_sm, apm_gender_ratio_pt | Rasio APM perempuan/laki-laki ×100; PT Papua Selatan kosong | indeks, 100=paritas | 2026 |
| participation_gap_13_15_vs_16_18_pp | APS 13–15 dikurangi APS 16–18 | poin persentase | 2026 |
| not_currently_attending_16_18_pct | 100 dikurangi APS 16–18; bukan dropout | persen | 2026 |
| school_type (Rapor) | SMA Umum/SMK Umum | kategori | 2025 |
| literacy_label_2025, numeracy_label_2025 | Label indikator A.1/A.2 asli | kategori | 2025 |
| literacy_change_label, numeracy_change_label | Arah atau kategori perubahan dari sumber | kategori | 2025 |

## Data peta
province_map.geojson: satu feature per provinsi, properti statistik identik dengan province_baseline.csv, ditambah source_province (label asli), source_code (kode asli, tidak unik), source_id (ID asli), geometry_repaired (boolean). ID dan properties.province adalah kunci unik untuk join. province_map_crosswalk.csv adalah pemetaan audit 38 baris.

## V3: province_analysis.csv (38 baris, 75 kolom)
Seluruh 26 kolom baseline dipertahankan; kolom tambahan di bawah. Prefix sma_ atau smk_ adalah jenjang spesifik dari Statistik SMA/SMK TA 2025/2026.
| Kolom/pola | Makna/unit |
|---|---|
| sma_/smk_school_count | satuan pendidikan |
| sma_/smk_new_student_count, student_count | peserta didik baru / seluruh peserta didik |
| sma_/smk_repeater_count, dropout_count, graduate_count | peserta didik mengulang / putus sekolah / lulus (angka absolut sumber, bukan turunan persentase workbook) |
| sma_/smk_head_and_teacher_count | kepala sekolah dan pendidik (bukan denominator rasio) |
| sma_/smk_nonteaching_staff_count | tenaga kependidikan |
| sma_/smk_class_group_count, classroom_count | rombongan belajar / ruang kelas |
| sma_/smk_lab_count, library_count, uks_count | sarana menurut tabel publikasi |
| sma_/smk_teacher_count | guru saja, cocok dengan guru_sma_count/guru_smk_count; tidak menghitung dua kali |
| sma_/smk_students_per_teacher | siswa / guru saja, orang per guru |
| population_16_18_2025_count | penduduk 16–18 Dukcapil tahun 2025 (orang) |
| enrolled_all_{sma,smlb,smk,paket_c,ma,salafiyah_ulya,bimas_non_islam,sm_total}_count | peserta didik semua umur pada jenjang SM sederajat menurut kategori administratif 2025/2026 (orang) |
| enrolled_age16_18_{kategori sama}_count | peserta didik usia 16–18 pada jenjang SM sederajat (orang) |
| apk_sm_admin_2025_26_pct | APK SM sederajat administratif, persen; boleh lebih dari 100 |
| apm_sm_admin_2025_26_pct | APM SM sederajat administratif, persen |
education_resources_national.csv berisi tiga scope per jenjang: Indonesia seperti sumber (termasuk Luar Negeri), Luar Negeri, 38 provinsi tanpa Luar Negeri (hasil jumlah, rasio tertimbang). education_age_2025_with_national.csv berisi 38 provinsi dan satu benchmark nasional sesuai publikasi. Jangan gabungkan nasional dalam model/ranking. province_analysis_map.geojson menambahkan kolom V3 pada geometri dan properti peta yang telah lolos audit. Semua sumber harus dibedakan dari BPS APS 2026. Lihat README sumber baru.
