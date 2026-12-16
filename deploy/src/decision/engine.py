"""Relative scores on the full provincial population. Display filters are downstream."""
from collections import OrderedDict
import numpy as np
import pandas as pd

APS = 'aps_16_18_pct'
POV = 'poverty_mar_2026_pct'
POP = 'population_16_18_2025_count'
SCENARIOS = OrderedDict(baseline=(60,25,15),access_only_emphasis=(80,20,0),retention_emphasis=(40,40,20))
AXES = ('akses','retensi','kemiskinan')

def weights(values):
    w=np.asarray(values,dtype=float)
    if w.shape!=(3,) or not np.isfinite(w).all() or (w<0).any() or abs(w.sum()-100)>1e-9:
        raise ValueError('Gunakan tiga bobot nonnegatif dengan total 100%.')
    return w

def normalize(x,percentile=False):
    if not np.isfinite(x.to_numpy(dtype=float)).all():
        raise ValueError('Ada nilai kosong atau tak hingga pada komponen skor.')
    if x.max()==x.min():
        return x*0.
    if percentile:
        return 100*(x.rank(method='average')-1)/(len(x)-1)
    return 100*(x-x.min())/(x.max()-x.min())

def score(df,school='SMA',w=(60,25,15),percentile=False):
    if school not in ('SMA','SMK') or len(df)!=38 or df.province.nunique()!=38 or df.province.isin(['INDONESIA','LUAR NEGERI']).any():
        raise ValueError('Pilih SMA/SMK dan gunakan 38 provinsi unik.')
    w=weights(w)
    d=pd.DataFrame({'province':df.province,'school_type':school,'akses':100-df[APS],
                    'retensi':df['dropout_'+school.lower()+'_pct'],'kemiskinan':df[POV]})
    if not d[list(AXES)].apply(lambda x:x.between(0,100)).all().all():
        raise ValueError('Persentase sumber tidak valid.')
    for name,v in zip(AXES,w):
        d['n_'+name]=normalize(d[name],percentile)
        d['bobot_'+name]=v
        d['kontribusi_'+name]=d['n_'+name]*v/100
    d['score']=d[['kontribusi_'+s for s in AXES]].sum(axis=1).round(10)
    d['rank']=d.score.rank(ascending=False,method='min').astype(int)
    return d.sort_values(['rank','province']).reset_index(drop=True)

def sensitivity(df,school):
    table=pd.concat([score(df,school,w).set_index('province')['rank'].rename(k)
                     for k,w in SCENARIOS.items()],axis=1)
    cols=list(SCENARIOS)
    table['min']=table[cols].min(axis=1)
    table['max']=table[cols].max(axis=1)
    table['delta_akses']=table[cols[1]]-table.baseline
    table['delta_retensi']=table[cols[2]]-table.baseline
    table['stabil_top5']=table['max']<=5
    table['persentil']=score(df,school,percentile=True).set_index('province')['rank']
    return table.sort_values('baseline')
