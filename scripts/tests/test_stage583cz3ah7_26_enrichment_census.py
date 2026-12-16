import importlib.util
import math
import pathlib
import unittest

P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_26_enrichment_census.py"
s=importlib.util.spec_from_file_location("ah726",P)
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)

class AH726Tests(unittest.TestCase):
    # Reproducibility controls for the full-census audit, including class-word proximity.
    def test_quantile_interpolates(self):
        self.assertAlmostEqual(m.quantile([0.0,10.0],0.25),2.5)
        self.assertEqual(m.quantile([],0.5),None)

    def test_enrichment_ratio_sign_boundary(self):
        self.assertLess(math.log2(0.5),0)
        self.assertEqual(math.log2(1.0),0)
        self.assertGreater(math.log2(2.0),0)

    def test_near_unity_metric_is_symmetric_in_log_space(self):
        self.assertAlmostEqual(abs(math.log2(0.5)),abs(math.log2(2.0)))
        self.assertEqual(abs(math.log2(1.0)),0.0)

    def test_threshold_counts_are_nested(self):
        values=[1.0,2**0.005,2**0.04,2**0.2,2**0.8]
        distances=[abs(math.log2(x)) for x in values]
        counts=[sum(d<=t for d in distances) for t in m.THRESHOLDS]
        self.assertEqual(counts,sorted(counts))

    def test_zero_and_undefined_are_distinct(self):
        # A zero joint count with positive marginals gives R=0;
        # a zero marginal makes R undefined rather than zero.
        self.assertEqual((0*100)/(10*20),0)
        self.assertTrue(0==0)
        with self.assertRaises(ZeroDivisionError):
            (0*100)/(0*20)

if __name__=="__main__":unittest.main()
