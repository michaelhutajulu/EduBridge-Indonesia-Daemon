"""Rebuild the map join from raw source + audited repair artifacts; no network/GIS runtime needed."""
import csv, json, math, re, hashlib, zipfile
from pathlib import Path
from collections import Counter
import pandas as pd
ROOT=Path(__file__).resolve().parent
GEO=ROOT/'data/external/geospatial'
OUT=ROOT/'data/processed'

def normalize(name):
    name=re.sub(r'\s+',' ',name.upper().strip()).replace('.','')
    return {'DAERAH ISTIMEWA YOGYAKARTA':'DI YOGYAKARTA','KEP BANGKA BELITUNG':'KEPULAUAN BANGKA BELITUNG','KEP RIAU':'KEPULAUAN RIAU'}.get(name,name)

def check_geometry(g):
    assert g['type'] in ('Polygon','MultiPolygon')
    polygons=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    assert polygons
    for polygon in polygons:
        assert polygon
        for ring in polygon:
            assert len(ring)>=4 and ring[0]==ring[-1]
            for xy in ring:
                assert len(xy)==2 and all(math.isfinite(x) for x in xy)
                assert 90<=xy[0]<=145 and -15<=xy[1]<=10

def build():
    archive=next(GEO.glob('*.zip'))
    raw=GEO/'indonesia-38-provinces.geojson'
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        for name in ['indonesia-38-provinces.geojson','DATA_LICENSE.md','metadata.json','README.md']:
            n=[x for x in z.namelist() if x.endswith('/'+name)]
            assert len(n)==1 and z.read(n[0])==(GEO/name).read_bytes(),name
    source=json.loads(raw.read_text(encoding='utf8'))
    repairs=json.loads((GEO/'geometry_repairs.geojson').read_text(encoding='utf8'))
    repair={f['properties']['PROVINSI']:f['geometry'] for f in repairs['features']}
    assert set(repair)=={'Papua Barat','Maluku'}
    df=pd.read_csv(OUT/'province_baseline.csv')
    assert len(df)==38 and df.province.nunique()==38
    lookup={r['province']:r for r in json.loads(df.to_json(orient='records',double_precision=12))}
    assert len(source['features'])==38
    cross=[]; features=[]
    for f in source['features']:
        p=f['properties']; name=p['PROVINSI']; key=normalize(name)
        assert key in lookup, key
        g=repair.get(name,f['geometry']); check_geometry(g)
        cross.append({'province':key,'source_province':name,'source_code':p['KODE_PROV'],'source_id':p['id'],'geometry_repaired':name in repair})
        features.append({'type':'Feature','id':key,'geometry':g,'properties':{**lookup[key],'source_province':name,'source_code':p['KODE_PROV'],'source_id':p['id'],'geometry_repaired':name in repair}})
    assert len({f['id'] for f in features})==38 and {f['id'] for f in features}==set(lookup)
    (OUT/'province_map.geojson').write_text(json.dumps({'type':'FeatureCollection','features':features},ensure_ascii=False,separators=(',',':'),allow_nan=False),encoding='utf8')
    pd.DataFrame(cross).sort_values('province').to_csv(OUT/'province_map_crosswalk.csv',index=False)
    inv=[]
    for p in sorted(GEO.iterdir()):
        if p.is_file():inv.append({'location':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
    pd.DataFrame(inv).to_csv(ROOT/'docs/geospatial_inventory.csv',index=False)
    print('PASS: 38/38 unique canonical province keys; two repaired geometries; all statistics joined.')
    print('Original duplicate codes:',{k:v for k,v in Counter(r['source_code'] for r in cross).items() if v>1})

if __name__=='__main__': build()
