import unittest, json, hashlib
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/processed'
class EducationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b=pd.read_csv(OUT/'province_baseline.csv')
        cls.d=pd.read_csv(OUT/'province_analysis.csv')
        cls.r=pd.read_csv(OUT/'education_resources_2025_26.csv')
        cls.a=pd.read_csv(OUT/'education_age_2025_with_national.csv')
        cls.n=pd.read_csv(OUT/'education_resources_national.csv')
    def test_merge_coverage(self):
        self.assertEqual(self.d.shape,(38,75))
        self.assertEqual(self.d.province.nunique(),38)
        pd.testing.assert_frame_equal(self.d[self.b.columns],self.b)
        self.assertEqual(self.d.isna().sum().sum(),1)
    def test_teacher_match(self):
        for t in ('sma','smk'):
            self.assertTrue((self.d[f'{t}_teacher_count']==self.d[f'guru_{t}_count']).all())
    def test_teacher_ratio(self):
        for t in ('sma','smk'):
            self.assertTrue(((self.d[f'{t}_student_count']/self.d[f'{t}_teacher_count'])-self.d[f'{t}_students_per_teacher']).abs().lt(1e-7).all())
    def test_ikhtisar(self):
        x=pd.read_csv(ROOT/'docs/education_crosscheck.csv')
        self.assertEqual(len(x),80)
        self.assertTrue(x.ikhtisar_5_cells_match.all())
        self.assertEqual(x.baseline_teacher_match.eq(True).sum(),76)
    def test_apm_apk(self):
        n=self.a.set_index('province').loc['INDONESIA']
        self.assertEqual(n.population_16_18_2025_count,13743669)
        self.assertEqual(n.apm_sm_admin_2025_26_pct,71.56)
        self.assertEqual(n.apk_sm_admin_2025_26_pct,96.87)
        for c,r in [('enrolled_age16_18_sm_total_count','apm_sm_admin_2025_26_pct'),('enrolled_all_sm_total_count','apk_sm_admin_2025_26_pct')]:
            self.assertTrue((self.a[c]/self.a.population_16_18_2025_count*100-self.a[r]).abs().le(.0051).all())
        self.assertTrue(self.a.apk_sm_admin_2025_26_pct.gt(100).any())
    def test_scope(self):
        for t in ['SMA','SMK']:
            q=self.n[self.n.school_type==t].set_index('scope')
            for c in ['student_count','teacher_count','school_count','dropout_count']:
                self.assertEqual(q.loc['INDONESIA',c]-q.loc['LUAR NEGERI',c],q.loc['38 PROVINSI (TANPA LUAR NEGERI)',c])
            self.assertEqual(self.d[f'{t.lower()}_student_count'].sum(),q.loc['38 PROVINSI (TANPA LUAR NEGERI)','student_count'])
    def test_dki_scope(self):
        d=self.d.set_index('province')
        self.assertEqual(d.loc['DKI JAKARTA','enrolled_all_sma_count']-d.loc['DKI JAKARTA','sma_student_count'],1149)
        self.assertEqual(d.loc['DKI JAKARTA','enrolled_all_smk_count']-d.loc['DKI JAKARTA','smk_student_count'],243)
    def test_source_hashes(self):
        x=pd.read_csv(ROOT/'docs/education_inventory.csv')
        self.assertEqual(len(x),6)
        for r in x.itertuples():
            p=ROOT/r.location
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),r.sha256)
            self.assertEqual(p.stat().st_size,r.bytes)
    def test_map_merge(self):
        mp=json.loads((OUT/'province_analysis_map.geojson').read_text())
        self.assertEqual(len(mp['features']),38)
        by=self.d.set_index('province')
        for f in mp['features']:
            self.assertEqual(f['properties']['province'],f['id'])
            self.assertEqual(f['properties']['population_16_18_2025_count'],by.loc[f['id'],'population_16_18_2025_count'])
            self.assertAlmostEqual(f['properties']['sma_students_per_teacher'],by.loc[f['id'],'sma_students_per_teacher'],places=7)
    def test_no_unsupported_headcount(self):
        self.assertFalse(any('out_of_school' in x or 'not_currently_attending_16_18_count' in x for x in self.d.columns))
if __name__=='__main__':unittest.main()
