import importlib.util
import math
import pathlib
import unittest

P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_27_full_word_concentration.py"
s=importlib.util.spec_from_file_location("ah727",P)
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)

class AH727Tests(unittest.TestCase):
    # Boundary, zero-policy, and multiplicity controls for the full census; class marginal output included.
    def test_log_distance_is_symmetric_around_one(self):
        self.assertAlmostEqual(abs(math.log2(0.5)),abs(math.log2(2.0)))
        self.assertEqual(abs(math.log2(1.0)),0.0)

    def test_summary_separates_zero_and_undefined(self):
        rows=[{"R":0.0},{"R":None},{"R":2.0},{"R":0.5}]
        x=m.summarize(rows)
        self.assertEqual(x["zero_R"],1)
        self.assertEqual(x["undefined_R"],1)
        self.assertEqual(x["positive_R"],2)

    def test_near_boundary_counts_are_nested(self):
        rows=[{"R":1.0},{"R":2**0.02},{"R":2**0.2},{"R":2**0.8}]
        x=m.summarize(rows)["near_unity"]
        values=[x[str(t)] for t in m.THRESHOLDS]
        self.assertEqual(values,sorted(values))

    def test_log_ratio_decomposition_identity(self):
        n,N,nw,nc=7,1000,35,50
        terms=math.log2(n)+math.log2(N)-math.log2(nw)-math.log2(nc)
        self.assertAlmostEqual(terms,math.log2(n*N/(nw*nc)),places=12)

    def test_exact_class_dedup_does_not_weight_multiplicity(self):
        component_values=[{"R":1.01},{"R":1.01},{"R":1.01},{"R":2.0}]
        class_values=[{"R":1.01},{"R":2.0}]
        self.assertEqual(m.summarize(component_values)["near_unity"]["0.1"],3)
        self.assertEqual(m.summarize(class_values)["near_unity"]["0.1"],1)

if __name__=="__main__":unittest.main()
