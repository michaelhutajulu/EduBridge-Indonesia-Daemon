"""Exploratory scenario review, not final official index or prediction."""
import pandas as pd
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def run():
    df=pd.read_csv(ROOT/'data/processed/province_baseline.csv')
    scenarios={'baseline':(60,25,15),'access_only_emphasis':(80,20,0),'retention_emphasis':(40,40,20)}
    rows=[]
    for lev in ['sma','smk']:
        cols=['not_currently_attending_16_18_pct',f'dropout_{lev}_pct','poverty_mar_2026_pct']
        x=df[cols]
        ranges=x.max()-x.min()
        norm=((x-x.min())/ranges.replace(0,1)).fillna(0)
        for scenario,weights in scenarios.items():
            score=(norm*weights).sum(axis=1)
            ranked=pd.DataFrame({'province':df.province,'school_type':lev.upper(),'scenario':scenario,'weight_access':weights[0],'weight_dropout':weights[1],'weight_poverty':weights[2],'score':score})
            ranked=ranked.sort_values(['score','province'],ascending=[False,True]).reset_index(drop=True)
            ranked['rank']=ranked.score.rank(method='min',ascending=False).astype(int)
            rows.append(ranked)
    out=pd.concat(rows,ignore_index=True)
    out.to_csv(ROOT/'reports/preliminary_priority_scenarios.csv',index=False,float_format='%.8f')
    print(out[out['rank']<=5].to_string(index=False))
if __name__=='__main__':run()
