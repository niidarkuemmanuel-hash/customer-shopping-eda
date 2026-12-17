import unittest
from pathlib import Path
import sys
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'src'))
from analysis import clean,summarize
from generate_data import generate
class AnalysisTests(unittest.TestCase):
    def setUp(self): self.raw=generate(); self.df,self.audit=clean(self.raw)
    def test_reproducibility(self): pd.testing.assert_frame_equal(self.raw,generate())
    def test_reconciliation(self):
        self.assertEqual(self.audit['raw_rows'],3060); self.assertEqual(self.audit['duplicates_removed'],60)
        self.assertEqual(self.audit['invalid_rows_removed'],12); self.assertEqual(len(self.df),2988)
    def test_valid_keys(self):
        self.assertTrue(self.df.transaction_id.is_unique); self.assertTrue((self.df.quantity>0).all()); self.assertFalse(self.df.channel.isna().any())
    def test_sales_formula(self):
        np.testing.assert_allclose(self.df.net_sales_ghs,(self.df.quantity*self.df.unit_price_ghs*(1-self.df.discount_rate)).round(2))
    def test_rollups(self):
        stats,cat,month,channels,disc=summarize(self.df)
        for table in [cat,month,channels,disc]:
            self.assertEqual(table.transactions.sum(),stats['transactions'])
            self.assertAlmostEqual(table.net_sales_ghs.sum(),stats['net_sales_ghs'],places=2)
        self.assertAlmostEqual(cat.share_pct.sum(),100)
    def test_conflicting_id(self):
        bad=self.raw.iloc[[0]].copy(); bad['quantity']=99
        with self.assertRaises(ValueError): clean(pd.concat([self.raw,bad]))
    def test_missing_column(self):
        with self.assertRaises(ValueError): clean(self.raw.drop(columns=['quantity']))
if __name__=='__main__': unittest.main()
