"""Pure computation and validation shared by Streamlit, standalone, and EDA."""
import json
from pathlib import Path
import pandas as pd
from scipy.stats import spearmanr
from src.decision.engine import APS,POV,POP,score,sensitivity
BASE=Path(__file__).resolve().parents[2]
INPUTS=['province_analysis.csv','province_analysis_map.geojson','national_benchmark.csv',
        'education_age_2025_with_national.csv','education_resources_national.csv','rapor_sma_smk_labels.csv']

def load(folder=BASE/'data/processed'):
    df,geo,nat,age,res,q=[json.loads((folder/f).read_text(encoding='utf8')) if f.endswith('.geojson')
                         else pd.read_csv(folder/f) for f in INPUTS]
    ids={x['id'] for x in geo['features']}
    if (df.shape!=(38,75) or df.province.nunique()!=38 or set(df.province)!=ids or len(geo['features'])!=38
            or set(age.province)!=ids|{'INDONESIA'} or len(age)!=39 or nat.province.tolist()!=['INDONESIA']
            or q.duplicated(['province','school_type']).any() or len(q)!=76):
        raise ValueError('Cakupan data provinsi, peta, atau referensi tidak cocok.')
    if df.drop(columns='apm_gender_ratio_pt').isna().any().any() or (df[POP]<=0).any():
        raise ValueError('Periksa indikator inti dan populasi.')
    for t in ['sma','smk']:
        if set(q.loc[q.school_type==t.upper()+' Umum','province'])!=ids:
            raise ValueError('Rapor tidak lengkap.')
        ref=res[(res.school_type==t.upper()) & res.scope.str.startswith('38 PROVINSI')].iloc[0]
        if (df[t+'_teacher_count']<=0).any() or any(df[t+'_'+k].sum()!=ref[k] for k in ['student_count','teacher_count']):
            raise ValueError('Cakupan siswa/guru tidak konsisten.')
    return df,geo,nat.iloc[0].to_dict(),age[age.province=='INDONESIA'].iloc[0].to_dict(),res,q

def rho(x,y):
    pairs=pd.DataFrame({'x':x,'y':y}).dropna()
    if len(pairs)<3 or min(pairs.nunique())<2:
        return None
    return float(spearmanr(pairs.x,pairs.y).statistic)

def fmt(n,places=2):
    return f'{n:,.{places}f}'.translate(str.maketrans(',.','.,'))

def actions(d,n,med,t,q):
    t=t.lower()
    school=t.upper()
    items=[]
    def add(title,why,who,action,monitor):
        items.append([title,why,who,action,monitor])
    if d[APS]<n[APS]:
        add('Telusuri hambatan akses',f'APS {fmt(d[APS])}% di bawah nasional {fmt(n[APS])}%.',
            'Dinas pendidikan dan pemerintah desa','Cocokkan daftar remaja yang tidak bersekolah dengan catatan kelulusan. Tanyakan biaya, jarak, dan ketersediaan layanan kepada keluarga.',
            'APS usia 16–18 dan proporsi kasus yang sudah diverifikasi.')
        if d[POP]>med[POP]:
            add('Periksa jangkauan layanan',f'Penduduk usia 16–18 pada 2025 sebanyak {fmt(d[POP],0)}, di atas median {fmt(med[POP],0)}. APS 2026 di bawah nasional.',
                'Perencana daerah','Petakan waktu tempuh dan daya tampung per kecamatan sebelum memilih lokasi penambahan layanan.',
                'Proporsi kecamatan dengan kebutuhan dan kapasitas terpetakan.')
    k='dropout_'+t+'_pct'
    if d[k]>med[k]:
        add('Tinjau retensi '+school,f'Putus sekolah {school} {fmt(d[k],3)}% melebihi median {fmt(med[k],3)}%.',
            'Kepala sekolah dan guru BK','Verifikasi alasan keluar dan pola ketidakhadiran pada sekolah negeri dan swasta. Tindak lanjuti bersama keluarga.',
            'Persentase putus sekolah per status dan cakupan tindak lanjut.')
    if d[POV]>n[POV]:
        add('Periksa akses bantuan',f'Kemiskinan {fmt(d[POV])}% di atas nasional {fmt(n[POV])}%.',
            'Dinas sosial dan satuan pendidikan','Periksa kelayakan dan jangkauan Program Indonesia Pintar bersama keluarga. Data provinsi tidak menentukan kelayakan siswa.',
            'Proporsi keluarga yang memenuhi syarat dan terlayani.')
    k=t+'_students_per_teacher'
    if d[k]>med[k]:
        add('Audit distribusi guru',f'Rasio {school} {fmt(d[k])} siswa per guru melebihi median {fmt(med[k])}.',
            'Dinas pendidikan provinsi','Bandingkan distribusi per mata pelajaran dan rombongan belajar antarsekolah sebelum memutuskan penempatan.',
            'Sebaran rasio dan jam mengajar per sekolah.')
    low=[label for label,key in [('literasi','literacy'),('numerasi','numeracy')] if q[key+'_label_2025']=='Kurang']
    if low:
        add('Dalami capaian belajar',f'Rapor 2025 mencatat kategori Kurang pada {" dan ".join(low)} {school}.',
            'Guru dan pengawas','Validasi kebutuhan melalui asesmen formatif pada kompetensi terkait.',
            'Perkembangan kompetensi dengan instrumen yang sebanding.')
    if not items:
        add('Periksa ketimpangan di dalam provinsi',f'APS {fmt(d[APS])}% dan putus sekolah {school} {fmt(d["dropout_"+t+"_pct"],3)}% tidak memicu penelaahan khusus.',
            'Dinas pendidikan','Periksa apakah kelompok tertentu tertinggal di balik angka agregat. Bandingkan kabupaten dengan definisi seragam.',
            'Rentang APS dan retensi antarkabupaten setelah data tersedia.')
    return items

def payload():
    df,geo,n,age,res,q=load()
    med=df.median(numeric_only=True).to_dict()
    cols=[c for c in df if not c.startswith('enrolled_')]
    data=json.loads(df[cols].set_index('province').to_json(orient='index',double_precision=15))
    for school in ['SMA','SMK']:
        z=score(df,school).set_index('province')
        sens=sensitivity(df,school).to_dict('index')
        rapor=q[q.school_type==school+' Umum'].set_index('province').to_dict('index')
        for p,row in data.items():
            row[school]={'components':z.loc[p,['n_akses','n_retensi','n_kemiskinan']].tolist(),
                         'sensitivity':sens[p],'quality':rapor[p],
                         'actions':actions(row,n,med,school,rapor[p])}
    for feature in geo['features']:
        feature.pop('properties',None)
    return dict(rows=data,geo=geo['features'],nat=n,age=age,med=med,
                ref=res[res.scope.str.startswith('38 PROVINSI')].set_index('school_type').to_dict('index'),
                correlations={k:rho(df[k],df[POV]) for k in [APS,'dropout_sma_pct','dropout_smk_pct']})
