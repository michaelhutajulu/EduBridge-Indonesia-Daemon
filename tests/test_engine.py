from pathlib import Path
import json,unittest
import numpy as np
import pandas as pd
from src.analytics.core import load,payload,rho,BASE,APS,POV,POP,fmt
from src.decision.engine import AXES,score,sensitivity,normalize,weights,SCENARIOS
class DecisionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df,_,cls.n,*_=load()
        cls.data=payload()
    def test_all_reference(self):
        ref=pd.read_csv(BASE/'reports/preliminary_priority_scenarios.csv')
        self.assertEqual(len(ref),228)
        for school in ['SMA','SMK']:
            for scenario,w in SCENARIOS.items():
                part=ref[(ref.school_type==school)&(ref.scenario==scenario)].set_index('province').sort_index()
                out=score(self.df,school,w).set_index('province').sort_index()
                self.assertTrue(part['rank'].equals(out['rank']))
                self.assertLess((out.score-part.score).abs().max(),1e-7)
    def test_weights(self):
        for bad in [(0,0,0),(101,0,-1),[np.nan,50,50],[100,0],[30,20,60],[50,np.inf,50]]:
            with self.assertRaises(ValueError):weights(bad)
    def test_constant_and_increase(self):
        self.assertTrue((normalize(pd.Series([7,7,7]))==0).all())
        self.assertEqual(normalize(pd.Series([1,3,5])).tolist(),[0,50,100])
    def test_no_missing_scores(self):
        changed=self.df.copy()
        changed.loc[0,APS]=np.nan
        with self.assertRaises(ValueError):score(changed)
    def test_tie_deterministic(self):
        x=self.df.copy()
        x[APS]=80
        x.loc[[0,1],APS]=70
        out=score(x,w=(100,0,0))
        self.assertEqual(out['rank'].head(3).tolist(),[1,1,3])
        pd.testing.assert_frame_equal(out,score(x.iloc[::-1],w=(100,0,0)))
    def test_totals_range(self):
        for school in ['SMA','SMK']:
            for pct in (True,False):
                for w in [*SCENARIOS.values(),[0,100,0],[40,5,55]]:
                    x=score(self.df,school,w,pct)
                    self.assertTrue(x.score.between(0,100).all())
                    self.assertTrue(np.allclose(x[['kontribusi_'+k for k in AXES]].sum(axis=1),x.score))
    def test_filter_and_scope(self):
        out=score(self.df)
        self.assertEqual(out.loc[out.province=='PAPUA TENGAH','rank'].item(),2)
        with self.assertRaises(ValueError):score(self.df.head())
        with self.assertRaises(ValueError):score(self.df,'SD')
    def test_score_increases_fixed_extremes(self):
        changed=self.df.copy()
        changed.loc[changed.province=='ACEH',APS]-=2
        old=score(self.df).set_index('province')
        new=score(changed).set_index('province')
        self.assertGreater(new.loc['ACEH','score'],old.loc['ACEH','score'])
    def test_rho_small_tie_constant(self):
        self.assertIsNone(rho([1,2],[0,1]))
        self.assertIsNone(rho([1,1,1],[1,2,3]))
        self.assertAlmostEqual(rho([1,1,2],[2,2,1]),-1)
        self.assertAlmostEqual(rho(self.df[POV],self.df[APS]),-.354415,5)
    def test_stable_candidates(self):
        for school in ['SMA','SMK']:
            x=sensitivity(self.df,school)
            self.assertEqual(set(x.index[x.stabil_top5]),{'PAPUA TENGAH','PAPUA PEGUNUNGAN','PAPUA SELATAN','GORONTALO'})
            self.assertEqual(int(((x.baseline<=5)&(x.persentil<=5)).sum()),4)
    def test_runtime_json(self):
        json.dumps(self.data,allow_nan=False)
        self.assertIsNone(self.data['rows']['PAPUA SELATAN']['apm_gender_ratio_pt'])
        self.assertEqual(len(self.data['geo']),38)
    def test_data_claims(self):
        self.assertEqual((self.df[APS]<self.n[APS]).sum(),23)
        self.assertEqual(((self.df[APS]<self.n[APS])&(self.df[POP]>self.df[POP].median())).sum(),12)
        self.assertEqual(fmt(self.df[APS].max()-self.df[APS].min()),'47,98')
        self.assertEqual(fmt(self.n['aps_13_15_pct']-self.n[APS]),'18,46')
    def test_evidence(self):
        for row in self.data['rows'].values():
            for school in ['SMA','SMK']:
                a=row[school]['actions']
                self.assertTrue(len(a)>0 and all(len(item)==5 and all(item) for item in a))
                labels=[item[0] for item in a]
                k='dropout_'+school.lower()+'_pct'
                self.assertEqual('Tinjau retensi '+school in labels,row[k]>self.data['med'][k])
                self.assertEqual('Telusuri hambatan akses' in labels,row[APS]<self.n[APS])
                self.assertEqual('Periksa akses bantuan' in labels,row[POV]>self.n[POV])
    def test_weighted_reference(self):
        for t in ['sma','smk']:
            self.assertAlmostEqual(self.data['ref'][t.upper()]['students_per_teacher'],
                   self.df[t+'_student_count'].sum()/self.df[t+'_teacher_count'].sum(),7)
    def test_regional_papua_sensitivity(self):
        self.assertEqual(sensitivity(self.df,'SMA').loc['PAPUA',['baseline','access_only_emphasis','retention_emphasis']].tolist(),[16,31,8])
    def test_static_rebuild(self):
        from src.ui.build import build
        expected=(BASE/'EduBridge.html').read_text(encoding='utf8')
        actual=build()
        if expected==actual:return
        # Allow only floating-point roundoff across OS/BLAS builds.
        def parts(text):
            head,rest=text.split("const DATA=",1)
            data,tail=rest.split(";\n",1)
            return head,json.loads(data),tail
        h1,d1,t1=parts(expected)
        h2,d2,t2=parts(actual)
        self.assertTrue(h1==h2 and t1==t2,"UI assets changed. Run python -m src.ui.build")
        def compare(x,y):
            if isinstance(x,dict):
                self.assertEqual(x.keys(),y.keys())
                for k in x:compare(x[k],y[k])
            elif isinstance(x,list):
                self.assertEqual(len(x),len(y))
                for a,b in zip(x,y):compare(a,b)
            elif isinstance(x,float):self.assertAlmostEqual(x,y,places=9)
            else:self.assertEqual(x,y)
        compare(d1,d2)
if __name__=='__main__':unittest.main()
