"""Run from package root: python prepare_data.py <directory with original 8 XLSX files>.
Requires openpyxl, pandas, scipy, pypdf. Does not modify original inputs.
Poverty is reproducibly extracted from the included BPS PDF Table 8.
"""
import csv, sys, re, hashlib
from pathlib import Path
import openpyxl
import pandas as pd
from extract_poverty import write_extract
ROOT=Path(__file__).resolve().parent
SRC=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'data/raw'
OUT=ROOT/'data/processed'; OUT.mkdir(parents=True,exist_ok=True)
def norm(s):
 s=re.sub(r'^PROVINSI\s+','',str(s).upper().strip()).replace('.','')
 s=re.sub(r'\s+',' ',s)
 aliases={'KEP BANGKA BELITUNG':'KEPULAUAN BANGKA BELITUNG','KEP RIAU':'KEPULAUAN RIAU','D I YOGYAKARTA':'DI YOGYAKARTA','DKI JAKARTA':'DKI JAKARTA'}
 return aliases.get(s,s)
def file(pattern):
 a=list(SRC.glob(pattern)); assert len(a)==1,(pattern,a);return a[0]
def workbook(pattern):
 return openpyxl.load_workbook(file(pattern),read_only=True,data_only=True)
def bps(pattern,cols,skip,allow_missing=False):
 s=workbook(pattern).active
 d={}
 for row in s.iter_rows(min_row=skip,values_only=True):
  if not row[0]:continue
  n=norm(row[0]);assert n not in d
  d[n]={k:(None if allow_missing and v in ("-",None) else float(v)) for k,v in zip(cols,row[1:])}
 assert len(d)==39 and 'INDONESIA' in d
 return d
aps=bps('Angka Partisipasi Sekolah*.xlsx',['aps_7_12_pct','aps_13_15_pct','aps_16_18_pct','aps_19_23_pct'],5)
rls=bps('Rata-Rata Lama Sekolah*.xlsx',['rls_15plus_years'],4)
gender=bps("Rasio Angka Partisipasi Murni*.xlsx",["apm_gender_ratio_sd","apm_gender_ratio_smp","apm_gender_ratio_sm","apm_gender_ratio_pt"],5,True)
def ministry(pattern,cols):
 s=workbook(pattern)['Data']; d={}
 for r in s.iter_rows(min_row=5,values_only=True):
  if not isinstance(r[1],int) or not r[2]: continue
  n=norm(r[2]);assert n not in d
  d[n]={key:r[idx] for key,idx in cols.items()}
 assert len(d)==38
 return d
sd=ministry('72599*.xlsx',{'dropout_sd_pct':5})
smp=ministry('7a721*.xlsx',{'dropout_smp_pct':5})
sm=ministry('3d85*.xlsx',{'dropout_sma_pct':5,'dropout_smk_pct':8,'dropout_sma_negeri_pct':3,'dropout_sma_swasta_pct':4,'dropout_smk_negeri_pct':6,'dropout_smk_swasta_pct':7})
guru=ministry('jumlah-guru*.xlsx',{'guru_sd_count':8,'guru_smp_count':11,'guru_sma_count':14,'guru_smk_count':17})
poverty={norm(r['province']):{'poverty_mar_2026_pct':float(r['poverty_mar_2026_pct']),'poverty_sep_2025_pct':float(r['poverty_sep_2025_pct'])} for r in write_extract()}
keys=set(aps)-{'INDONESIA'}
assert len(keys)==38
for d in [rls,sd,smp,sm,guru,poverty,gender]:
 assert set(d)-{'INDONESIA'}==keys,(keys-set(d),set(d)-keys)
records=[]
for n in sorted(keys):
 row={'province':n,**aps[n],**rls[n],**sd[n],**smp[n],**sm[n],**guru[n],**poverty[n],**gender[n]}
 row['participation_gap_13_15_vs_16_18_pp']=round(row['aps_13_15_pct']-row['aps_16_18_pct'],2)
 row['not_currently_attending_16_18_pct']=round(100-row['aps_16_18_pct'],2)
 records.append(row)
df=pd.DataFrame(records)
assert df.shape[0]==38 and not df.drop(columns=["apm_gender_ratio_pt"]).isna().any().any()
assert df.loc[df.apm_gender_ratio_pt.isna(),"province"].tolist()==["PAPUA SELATAN"]
for c in df.columns:
 if c.endswith('_pct'):assert df[c].between(0,100).all(),c
 if c.endswith('_count'):assert (df[c]>=0).all(),c
df.to_csv(OUT/'province_baseline.csv',index=False,float_format='%.10g')
bench={'province':'INDONESIA',**aps['INDONESIA'],**rls['INDONESIA'],**poverty['INDONESIA'],**gender['INDONESIA']}
pd.DataFrame([bench]).to_csv(OUT/'national_benchmark.csv',index=False)
# Rapor: real regional values are category labels/direction, not numeric scores.
w=workbook('data-rapor*.xlsx'); quality=[]
for s in w:
 if s.title in ['Metadata','Nasional']:continue
 s.reset_dimensions()
 rows=list(s.iter_rows(min_row=6,max_row=13,values_only=True))
 ids=rows[0]; i=ids.index('A.1'); j=ids.index('A.2')
 for r in rows[3:]:
  if r[1]=='-' and r[2] in ['SMA Umum','SMK Umum'] and r[3]=='Semua (Negeri dan Swasta)':
   quality.append({'province':norm(r[0]),'school_type':r[2],'literacy_label_2025':r[i],'literacy_change_label':r[i+1],'numeracy_label_2025':r[j],'numeracy_change_label':r[j+1]})
q=pd.DataFrame(quality); assert len(q)==76 and set(q.province)==keys and not q.duplicated(['province','school_type']).any()
q.to_csv(OUT/'rapor_sma_smk_labels.csv',index=False)
inv=[]
for p in sorted(SRC.glob('*.xlsx'))+sorted((ROOT/'data/external/sources').glob('*')):
 inv.append({'original_filename':p.name,'location':('data/raw/' if p.suffix=='.xlsx' else 'data/external/sources/')+p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
pd.DataFrame(inv).to_csv(ROOT/'docs/input_inventory.csv',index=False)
print('PASS 38 provinces; no null in core; one source-missing gender PT; 76 Rapor rows; matched all inputs.')
print('National:',bench)
print('Range:',df.loc[df.aps_16_18_pct.idxmin(),['province','aps_16_18_pct']].to_dict(),df.loc[df.aps_16_18_pct.idxmax(),['province','aps_16_18_pct']].to_dict())
print('Spearman:',df[['aps_16_18_pct','poverty_mar_2026_pct','dropout_sma_pct','dropout_smk_pct','rls_15plus_years']].corr(method='spearman').round(3).to_string())
print('Sumut:',df[df.province=='SUMATERA UTARA'].to_dict('records'))
print('Rapor counts:',q[['literacy_label_2025','numeracy_label_2025']].apply(pd.Series.value_counts).to_string())

# Map integration uses audited local geometry and a canonical province key.
from prepare_geo import build as build_geo
build_geo()

# V3: integrate previously validated baseline with supplementary education tables.
from prepare_education import build as build_education
build_education()
