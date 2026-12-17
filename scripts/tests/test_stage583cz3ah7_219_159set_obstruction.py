import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_219_159set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7219",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7219Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(159,159),1-sum((158-r)*ah.C(159,r) for r in range(2,158)))
        self.assertEqual(ah.deficit(159,158),-sum((158-r)*ah.C(158,r) for r in range(2,158)))
    def test_delta_identity(self):
        for m in range(159,184):
            self.assertEqual(ah.delta(m),ah.C(m,159)-ah.C(m,158)-sum(ah.C(m,r) for r in range(2,158)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(471,478)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(474,487):
            self.assertGreater(ah.delta(m+1)*ah.C(m,158),ah.delta(m)*ah.C(m+1,158))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(474),48777321098686996133458270765363446664383334815655729508695637854108019408048060390262604929355519362353313461548295570260482563999267602535504)
        with self.assertRaises(ValueError): ah.universal_bound(473)
if __name__=="__main__": unittest.main()
