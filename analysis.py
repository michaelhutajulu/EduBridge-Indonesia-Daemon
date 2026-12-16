"""Run from root with python analysis.py. No network or interaction required."""
from src.analytics.core import BASE,load,rho,fmt,APS,POV,POP
from src.decision.engine import score,sensitivity,SCENARIOS
import pandas as pd

OUT=BASE/'reports/eda'
def run():
    OUT.mkdir(exist_ok=True,parents=True)
    df,geo,nat,age,res,quality=load()
    d=df.set_index('province')
    stats=d.describe().T
    stats['missing']=d.isna().sum()
    stats['iqr']=stats['75%']-stats['25%']
    stats['lower']=stats['25%']-1.5*stats.iqr
    stats['upper']=stats['75%']+1.5*stats.iqr
    stats.to_csv(OUT/'descriptive.csv')
    k=[APS,'aps_13_15_pct','rls_15plus_years',POV,'dropout_sma_pct','dropout_smk_pct',POP,'sma_students_per_teacher','smk_students_per_teacher']
    vals=d[k]
    flagged=[(p,c,v) for c in k for p,v in vals[c].items() if v<stats.loc[c,'lower'] or v>stats.loc[c,'upper']]
    pd.DataFrame(flagged,columns=['province','variable','value']).to_csv(OUT/'tukey_flags.csv',index=False)
    vals.corr(method='spearman').to_csv(OUT/'spearman_38.csv')
    selected=vals.nsmallest(2,APS).index
    left=vals.drop(selected)
    left.corr(method='spearman').to_csv(OUT/'spearman_36_check.csv')
    threshold=vals[POP].median()
    low=vals[APS]<nat[APS]
    large=vals[POP]>threshold
    segment=vals[[APS,POP]].assign(aps_bawah_nasional=low,populasi_atas_median=large)
    segment.to_csv(OUT/'scale.csv')
    scores=[]
    for school in ['SMA','SMK']:
        for scenario,w in SCENARIOS.items():
            scores.append(score(df,school,w).assign(scenario=scenario))
        sensitivity(df,school).to_csv(OUT/f'stability_{school}.csv')
    table=pd.concat(scores,ignore_index=True)
    table.to_csv(OUT/'scores.csv',index=False,float_format='%.10f')
    ref=pd.read_csv(BASE/'reports/preliminary_priority_scenarios.csv')
    z=table.merge(ref,on=['school_type','scenario','province'],validate='1:1')
    assert len(z)==228 and z['rank_x'].equals(z['rank_y']) and (z.score_x-z.score_y).abs().max()<1e-7
    lo,hi=vals[APS].idxmin(),vals[APS].idxmax()
    rows=[f"""# Pemerataan pendidikan menengah
Kami membandingkan {len(d)} provinsi. Dari {d.shape[1]+1} kolom termasuk kunci, {int(stats.missing.sum())} sel hilang pada rasio gender pendidikan tinggi. Sel ini dibiarkan kosong. Lihat descriptive.csv untuk jumlah valid dan kuartil. Daftar tukey_flags.csv menandai nilai di luar Q1 − 1,5 IQR atau Q3 + 1,5 IQR pada sembilan variabel pokok. Semua tetap dipakai.

## Akses, skala layanan, dan retensi
APS BPS 2026 usia 13–15 sebesar {fmt(nat['aps_13_15_pct'])}% dan usia 16–18 sebesar {fmt(nat[APS])}%, berbeda {fmt(nat['aps_13_15_pct']-nat[APS])} poin persentase. Dua kelompok usia tidak mewakili perjalanan siswa yang sama. Komplemen APS juga mencakup yang sudah menyelesaikan sekolah.

APS {lo.title()} {fmt(vals.loc[lo,APS])}% dan {hi.title().replace('Di ','DI ')} {fmt(vals.loc[hi,APS])}% berselisih {fmt(vals[APS].max()-vals[APS].min())} poin. {low.sum()} provinsi di bawah nasional, {int((low&large).sum())} di antaranya berpopulasi 16–18 di atas median {fmt(threshold,1)} jiwa. Jawa Barat menampung {fmt(vals.loc['JAWA BARAT',POP],0)} remaja usia itu pada 2025, dengan APS {fmt(vals.loc['JAWA BARAT',APS])}% pada 2026. Lihat scale.csv. Populasi Dukcapil dan APS berbeda tahun serta kerangka. Kami tidak menghitung jumlah anak tidak sekolah.

## Kepekaan hubungan
Pada 38 provinsi, korelasi peringkat kemiskinan Maret 2026 dengan APS sebesar {fmt(rho(vals[POV],vals[APS]),3)} dan dengan putus sekolah SMK 2025/2026 sebesar {fmt(rho(vals[POV],vals['dropout_smk_pct']),3)}. Sebagai pemeriksaan pengaruh dua APS terendah ({', '.join(selected)}), korelasi pada 36 provinsi lainnya menjadi {fmt(rho(left[POV],left[APS]),3)} dan {fmt(rho(left[POV],left['dropout_smk_pct']),3)}. Ini pemeriksaan eksploratif, bukan penghapusan data dalam skor. Hubungan antarwilayah tidak mengidentifikasi penyebab atau kondisi individu. Setiap provinsi berbobot sama. Ketidakpastian survei tidak tersedia dalam berkas, jadi perbedaan kecil perlu dibaca hati-hati.

## Prioritas kajian
Tiga komponen memakai min–maks seluruh wilayah. Kami menguji bobot dasar 60/25/15, fokus akses 80/20/0, dan fokus retensi 40/40/20. Normalisasi alternatif menggunakan 100 × (peringkat rata-rata menaik − 1) / 37 dan bobot dasar. Nilai konstan diberi nol. Nilai seri pada skor menggunakan posisi minimum. Kolom delta pada berkas stabilitas adalah posisi skenario dikurangi posisi dasar. Nilai negatif berarti urutan lebih awal. Semua 228 peringkat cocok dengan referensi V3.
"""]
    for t in ['SMA','SMK']:
        s=sensitivity(df,t)
        biggest=(s['max']-s['min']).idxmax()
        rows.append(f"""### {t}
Wilayah yang selalu masuk lima besar: {', '.join(s.index[s.stabil_top5])}. Rentang terbesar di {biggest}, dari {s.loc[biggest,'min']} hingga {s.loc[biggest,'max']}. Dengan persentil, {int(((s.baseline<=5)&(s.persentil<=5)).sum())} dari lima wilayah dasar bertahan. Lihat stability_{t}.csv serta scores.csv untuk nilai mentah, skala dan kontribusi per komponen.
""")
    rows.append("""## Implikasi
Untuk Papua Pegunungan, dinas dan sekolah dapat memverifikasi alasan siswa keluar menurut status sekolah dan memantau retensi. Untuk Papua Tengah, telusuri jangkauan layanan, biaya perjalanan dan status kelulusan sebelum memilih program. Pantau APS berikutnya dan proporsi kasus terverifikasi. Di Jawa Barat, perencana dapat menguji jangkauan layanan per kecamatan karena skala penduduk. Data ini tidak menetapkan sasaran anggaran.

Akses, retensi, dan kemiskinan dapat mengandung informasi yang sama. Skor peka terhadap bobot dan nilai ekstrem. Gunakan pemeriksaan lapangan sebelum membuat keputusan. Definisi, periode dan sumber terperinci terdapat di docs/DATA_DICTIONARY.md dan docs/DATA_SOURCES.md dari akar proyek.""")
    (OUT/'TEMUAN.md').write_text('\n'.join(rows),encoding='utf8')
    print('PASS EDA: 38 provinces, 228 scores, six scenarios, 2 normalization methods.')
if __name__=='__main__':run()
