import json,hashlib,zipfile,unittest
from pathlib import Path
import pandas as pd
from prepare_geo import check_geometry, normalize
ROOT=Path(__file__).resolve().parents[1]
GEO=ROOT/'data/external/geospatial'
class GeoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw=json.loads((GEO/'indonesia-38-provinces.geojson').read_text(encoding='utf8'))
        cls.out=json.loads((ROOT/'data/processed/province_map.geojson').read_text(encoding='utf8'))
        cls.df=pd.read_csv(ROOT/'data/processed/province_baseline.csv').set_index('province')
    def test_join_keys(self):
        keys=[f['id'] for f in self.out['features']]
        self.assertEqual(len(keys),38)
        self.assertEqual(set(keys),set(self.df.index))
        self.assertEqual(len(set(keys)),38)
    def test_data_values(self):
        for f in self.out['features']:
            p=f['properties']; self.assertEqual(f['id'],p['province'])
            for col,v in self.df.loc[f['id']].items():
                if pd.isna(v):self.assertIsNone(p[col])
                elif isinstance(v,str):self.assertEqual(p[col],v)
                else:self.assertAlmostEqual(p[col],v,places=9)
    def test_geometry_structure(self):
        for f in self.out['features']:check_geometry(f['geometry'])
    def test_repair_scope(self):
        raw={normalize(f['properties']['PROVINSI']):f['geometry'] for f in self.raw['features']}
        changed={f['id'] for f in self.out['features'] if f['geometry']!=raw[f['id']]}
        self.assertEqual(changed,{'PAPUA BARAT','MALUKU'})
        self.assertEqual({f['id'] for f in self.out['features'] if f['properties']['geometry_repaired']},changed)
    def test_crosswalk(self):
        c=pd.read_csv(ROOT/'data/processed/province_map_crosswalk.csv',dtype={'source_code':str})
        self.assertEqual(len(c),38)
        self.assertEqual(set(c.province),set(self.df.index))
        self.assertEqual(c.source_code.value_counts().loc['91'],4)
        self.assertEqual(c.source_code.value_counts().loc['92'],2)
    def test_archive(self):
        z=zipfile.ZipFile(next(GEO.glob('*.zip')))
        self.assertIsNone(z.testzip())
        for name in ['indonesia-38-provinces.geojson','DATA_LICENSE.md','metadata.json','README.md']:
            n=next(n for n in z.namelist() if n.endswith('/'+name))
            self.assertEqual(z.read(n),(GEO/name).read_bytes())
    def test_inventory(self):
        for r in pd.read_csv(ROOT/'docs/geospatial_inventory.csv').itertuples():
            self.assertEqual(hashlib.sha256((ROOT/r.location).read_bytes()).hexdigest(),r.sha256)
if __name__=='__main__':unittest.main()
