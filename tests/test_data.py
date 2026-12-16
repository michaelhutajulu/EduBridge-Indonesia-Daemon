from pathlib import Path
import unittest
import hashlib
import pandas as pd
from extract_poverty import extract
ROOT = Path(__file__).resolve().parents[1]
class DataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(ROOT/'data/processed/province_baseline.csv')
        cls.nat = pd.read_csv(ROOT/'data/processed/national_benchmark.csv')
    def test_keys(self):
        self.assertEqual(self.df.shape,(38,26))
        self.assertEqual(self.df.province.nunique(),38)
        self.assertNotIn('INDONESIA',self.df.province.tolist())
    def test_missing(self):
        self.assertEqual(int(self.df.isna().sum().sum()),1)
        self.assertEqual(self.df.loc[self.df.apm_gender_ratio_pt.isna(),'province'].tolist(),['PAPUA SELATAN'])
    def test_ranges(self):
        for c in self.df:
            if c.endswith('_pct'): self.assertTrue(self.df[c].between(0,100).all(),c)
            if c.endswith('_count'): self.assertTrue((self.df[c]>=0).all(),c)
    def test_national(self):
        self.assertEqual(self.nat.shape,(1,12))
        self.assertEqual(self.nat.aps_16_18_pct.iloc[0],77.91)
        self.assertEqual(self.nat.poverty_mar_2026_pct.iloc[0],8.07)
    def test_poverty_source(self):
        csv = pd.read_csv(ROOT/'data/external/poverty_bps_table8.csv')
        pdf = next((ROOT/'data/external/sources').glob('*.pdf'))
        pd.testing.assert_frame_equal(csv,pd.DataFrame(extract(pdf)))
        self.assertEqual(len(csv),39)
        cols=['poverty_sep_2025_pct','poverty_mar_2026_pct']
        a=csv.set_index('province').loc[self.df.province,cols]
        pd.testing.assert_frame_equal(a,self.df.set_index('province')[cols])
    def test_rapor(self):
        r=pd.read_csv(ROOT/'data/processed/rapor_sma_smk_labels.csv')
        self.assertEqual(r.shape,(76,6))
        self.assertFalse(r.duplicated(['province','school_type']).any())
        self.assertEqual(set(r.province),set(self.df.province))
    def test_raw_files(self):
        inv=pd.read_csv(ROOT/'docs/input_inventory.csv')
        self.assertEqual(len(inv),10)
        for r in inv.itertuples():
            p=ROOT/r.location
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),r.sha256)
    def test_derived(self):
        self.assertTrue(((100-self.df.aps_16_18_pct)-self.df.not_currently_attending_16_18_pct).abs().lt(1e-8).all())
        self.assertTrue(((self.df.aps_13_15_pct-self.df.aps_16_18_pct)-self.df.participation_gap_13_15_vs_16_18_pp).abs().lt(1e-8).all())
if __name__=='__main__':unittest.main()
