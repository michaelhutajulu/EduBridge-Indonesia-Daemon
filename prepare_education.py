"""Verified extraction of the four additional official 2025/26 publications.
The Ikhtisar pages are also archived as Poppler layout text for portability.
"""
from pathlib import Path
import hashlib, json, re
import pandas as pd
from pypdf import PdfReader
from prepare_geo import normalize
ROOT=Path(__file__).resolve().parent
SRC=ROOT/'data/external/education'
OUT=ROOT/'data/processed'
DOC=ROOT/'docs'
COUNT=r'(?:\d{1,3}(?:\.\d{3})+|\d+|-)'
NUM=r'(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d+)?|-'
def parse(text,cols,coded=True):
    records=[]
    for l in text.splitlines():
        p=l.split()
        if not p: continue
        n=len(cols)
        national=p[0]=='Indonesia'
        numbered=p[0].isdigit() and 1<=int(p[0])<=39
        start=0 if national else (2 if coded else 1)
        if not (national or numbered) or len(p)<=n+start: continue
        if not all(re.fullmatch(NUM,x) for x in p[-n:]): continue
        name=normalize(' '.join(p[start:-n]))
        if not name or not name[0].isalpha(): continue
        vals=[(0 if x=='-' else float(x.replace('.','').replace(',','.')) if ',' in x else int(x.replace('.',''))) for x in p[-n:]]
        records.append(dict(province=name,**dict(zip(cols,vals))))
    df=pd.DataFrame(records).set_index('province')
    assert df.index.is_unique,df.index
    return df
def get(pattern):
    return next(SRC.glob(pattern))
def page(pdf,n,cols):
    return parse(pdf.pages[n-1].extract_text(extraction_mode='layout'),cols)
def check_totals(df,cols):
    for c in cols:
        assert df.loc['INDONESIA',c]==df.drop(index='INDONESIA')[c].sum(),(c,df.loc['INDONESIA',c],df.drop(index='INDONESIA')[c].sum())
def build():
    baseline=pd.read_csv(OUT/'province_baseline.csv').set_index('province')
    keys=set(baseline.index)
    resources=[]; checks=[]; national=[]
    for typ,pattern,pages,ip in [('sma','statistik-sekolah-menengah-atas*',(23,26,122),26),('smk','statistik-sekolah-menengah-kejuruan*',(25,28,132),28)]:
        pdf=PdfReader(get(pattern))
        a=page(pdf,pages[0],['school_count','new_student_count','student_count','repeater_count','dropout_count','graduate_count'])
        b=page(pdf,pages[1],['head_and_teacher_count','nonteaching_staff_count','class_group_count','classroom_count','lab_count','library_count','uks_count'])
        c=page(pdf,pages[2],['male_public','male_private','male_total','female_public','female_private','female_total','teacher_public','teacher_private','teacher_count'])
        assert set(a.index)==set(b.index)==set(c.index)==keys|{'INDONESIA','LUAR NEGERI'}
        for frame in [a,b,c]: check_totals(frame,frame.columns)
        assert (c.male_total+c.female_total==c.teacher_count).all()
        assert (c.teacher_public+c.teacher_private==c.teacher_count).all()
        assert (c.male_public+c.male_private==c.male_total).all()
        assert (c.female_public+c.female_private==c.female_total).all()
        raw=a.join(b).join(c[['teacher_count']])
        assert (raw.head_and_teacher_count>=raw.teacher_count).all()
        assert (raw.loc[baseline.index,'teacher_count']==baseline[f'guru_{typ}_count']).all()
        cols=['school_count','new_student_count','student_count','graduate_count','head_and_teacher_count']
        ikh=parse((SRC/'extracted'/f'ikhtisar_pdf_page_{ip}.txt').read_text(encoding='utf8'),cols,coded=False)
        pd.testing.assert_frame_equal(raw[cols].sort_index(),ikh.sort_index())
        for p in raw.index:
            checks.append({'school_type':typ.upper(),'province':p,'ikhtisar_5_cells_match':True,'baseline_teacher_match':True if p in keys else None})
        # Avoid false measures of individual class size / teacher workload.
        raw['students_per_teacher']=raw.student_count/raw.teacher_count
        for loc in ['INDONESIA','LUAR NEGERI']:
            national.append({'scope':loc,'school_type':typ.upper(),**raw.loc[loc].to_dict()})
        domestic=raw.loc[baseline.index].copy()
        row={c:domestic[c].sum() for c in raw if c!='students_per_teacher'}
        row['students_per_teacher']=row['student_count']/row['teacher_count']
        national.append({'scope':'38 PROVINSI (TANPA LUAR NEGERI)','school_type':typ.upper(),**row})
        resources.append(domestic.add_prefix(typ+'_'))
    rr=resources[0].join(resources[1])
    ar=['population_16_18_2025_count']+['enrolled_all_'+x+'_count' for x in ['sma','smlb','smk','paket_c','ma','salafiyah_ulya','bimas_non_islam','sm_total']]+['enrolled_age16_18_'+x+'_count' for x in ['sma','smlb','smk','paket_c','ma','salafiyah_ulya','bimas_non_islam','sm_total']]+['apk_sm_admin_2025_26_pct','apm_sm_admin_2025_26_pct']
    age=page(PdfReader(get('apk-apm*')),12,ar)
    assert set(age.index)==keys|{'INDONESIA'}
    check_totals(age,ar[:17])
    for i in [1,9]:
        assert (age[ar[i:i+7]].sum(axis=1)==age[ar[i+7]]).all()
    for rate,num in [(ar[-2],ar[8]),(ar[-1],ar[16])]:
        assert ((age[num]/age[ar[0]]*100-age[rate]).abs()<=.0051).all()
    assert age[ar[-1]].between(0,100).all()
    for typ in ['sma','smk']:
        diff=age.loc[rr.index,f'enrolled_all_{typ}_count']-rr[f'{typ}_student_count']
        assert diff[diff!=0].to_dict()=={'DKI JAKARTA': int(next(x['student_count'] for x in national if x['scope']=='LUAR NEGERI' and x['school_type']==typ.upper()))}
    age.to_csv(OUT/'education_age_2025_with_national.csv',float_format='%.10g')
    age=age.loc[baseline.index]
    # Keep population as context, never produce unsupported ATS headcount.
    rr.to_csv(OUT/'education_resources_2025_26.csv',float_format='%.10g')
    age.to_csv(OUT/'education_age_2025.csv',float_format='%.10g')
    pd.DataFrame(national).to_csv(OUT/'education_resources_national.csv',index=False,float_format='%.10g')
    pd.DataFrame(checks).to_csv(DOC/'education_crosscheck.csv',index=False)
    merged=baseline.join(rr,validate='one_to_one').join(age,validate='one_to_one')
    assert len(merged)==38 and merged.index.is_unique and merged.isna().sum().sum()==1
    merged.to_csv(OUT/'province_analysis.csv',float_format='%.10g')
    mp=json.loads((OUT/'province_map.geojson').read_text(encoding='utf8'))
    look=json.loads(merged.to_json(orient='index',double_precision=12))
    for f in mp['features']:
        f['properties'].update(look[f['id']])
    (OUT/'province_analysis_map.geojson').write_text(json.dumps(mp,ensure_ascii=False,separators=(',',':'),allow_nan=False),encoding='utf8')
    files=sorted(SRC.glob('*.pdf'))+sorted((SRC/'extracted').glob('*.txt'))
    pd.DataFrame([{'location':p.relative_to(ROOT).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files]).to_csv(DOC/'education_inventory.csv',index=False)
    print('PASS 38 provinces, 76 teacher counts match XLSX, 400 Ikhtisar values match primary tables (38+overseas+national × 2 × 5).')
    print('PASS totals, component sums, APK/APM rate rounding, DKI overseas reconciliation, 38 map join. APK may exceed 100.')
    print('Merged dimensions:',merged.shape[0],merged.shape[1]+1)
    print(pd.DataFrame(national)[['scope','school_type','student_count','teacher_count','students_per_teacher']].to_string(index=False))
    print('Top access context:',merged[['aps_16_18_pct','population_16_18_2025_count','apm_sm_admin_2025_26_pct','sma_students_per_teacher','smk_students_per_teacher']].sort_values('aps_16_18_pct').head().to_string())
    for typ in ['sma','smk']:
        d=(merged[f'{typ}_dropout_count']/merged[f'{typ}_student_count']*100-merged[f'dropout_{typ}_pct']).abs()
        print(f'{typ}: difference from published dropout percentage (pp), max {d.max():.6f}; retain published rate, do not derive from current headcount.')
if __name__=='__main__': build()
