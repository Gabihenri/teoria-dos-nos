import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_217_157set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7217",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7217Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(157,157),1-sum((156-r)*ah.C(157,r) for r in range(2,156)))
        self.assertEqual(ah.deficit(157,156),-sum((156-r)*ah.C(156,r) for r in range(2,156)))
    def test_delta_identity(self):
        for m in range(157,182):
            self.assertEqual(ah.delta(m),ah.C(m,157)-ah.C(m,156)-sum(ah.C(m,r) for r in range(2,156)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(465,472)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(468,481):
            self.assertGreater(ah.delta(m+1)*ah.C(m,156),ah.delta(m)*ah.C(m+1,156))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(468),762145642166981744265353793534781540782789920690065666047511482830483599794780620588389338947321528401578075735632933871986338133982377557768)
        with self.assertRaises(ValueError): ah.universal_bound(467)
if __name__=="__main__": unittest.main()
