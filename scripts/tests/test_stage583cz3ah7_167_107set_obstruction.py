import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_167_107set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7167",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7167Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(107,107),1-sum((106-r)*ah.C(107,r) for r in range(2,106)))
        self.assertEqual(ah.deficit(107,106),-sum((106-r)*ah.C(106,r) for r in range(2,106)))
    def test_delta_exact(self):
        expected=[
        -4334772866817630117405938276350500490217164223941634367328272250166572075591893537756,
        -3405074877382281381162671015490166579532192980351472135902034114120019156871901709327,
        -472729600189548218503822222376052508835529550264667223398638582360619272972162368250,
        6195401660996305021729636761388500312148422470947918483337276855695026273692915357063]
        self.assertEqual([ah.delta(m) for m in range(315,319)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (315,316,317)))
        self.assertGreater(ah.delta(318),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(318,328):
            self.assertGreater(ah.delta(m+1)*ah.C(m,106),ah.delta(m)*ah.C(m+1,106))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(318),533996758930118182978663315380982873078814564652597060158705676275299241714934494570691310632440)
        with self.assertRaises(ValueError): ah.universal_bound(317)
if __name__=="__main__": unittest.main()
