import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_174_114set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7174",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7174Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(114,114),1-sum((113-r)*ah.C(114,r) for r in range(2,113)))
        self.assertEqual(ah.deficit(114,113),-sum((113-r)*ah.C(113,r) for r in range(2,113)))
    def test_delta_exact(self):
        expected=[
        -2512766350163491071443738105754136241843046257684389840807328291051373903797840273263203007,
        -1969014556626266350960261779537682283495479548869515354643192054181447293385053223767286350,
        -259291204584171195208126189167904218904399920202416144324300015829043610738029991213775037,
        3626128967931344907146381991759930221035390166286420121208681379263384878186746158360548668]
        self.assertEqual([ah.delta(m) for m in range(336,340)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (336,337,338)))
        self.assertGreater(ah.delta(339),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(339,351):
            self.assertGreater(ah.delta(m+1)*ah.C(m,113),ah.delta(m)*ah.C(m+1,113))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(339),1119872371059602199160709795225703879684849571881127576467121526173250033801398544677041357628646902319)
        with self.assertRaises(ValueError): ah.universal_bound(338)
if __name__=="__main__": unittest.main()
