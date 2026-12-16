"""Optional repeat of the two GEOS make-valid operations, requires GDAL ogr2ogr in PATH."""
from pathlib import Path
import json, subprocess, tempfile
ROOT=Path(__file__).resolve().parent
GEO=ROOT/'data/external/geospatial'
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'repaired.geojson'
    subprocess.run(['ogr2ogr','-f','GeoJSON',str(p),str(GEO/'indonesia-38-provinces.geojson'),'-makevalid','-nlt','MULTIPOLYGON'],check=True)
    rep=json.loads(p.read_text(encoding='utf8'))
    features=[f for f in rep['features'] if f['properties']['PROVINSI'] in {'Papua Barat','Maluku'}]
    assert len(features)==2
    (GEO/'geometry_repairs.geojson').write_text(json.dumps({'type':'FeatureCollection','features':features},ensure_ascii=False,separators=(',',':')),encoding='utf8')
