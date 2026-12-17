import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_115_55set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7115",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7115Tests(unittest.TestCase):
    def test_fifty_four_generator_star_exception(self):
        counts=[0]*54
        counts[0]=54
        self.assertEqual(ah.generated_55sets_upper_bound(*counts),
                         sum(ah.C(54,r) for r in range(2,54))+1)

    def test_direct_fifty_fifth_set_generator(self):
        counts=[0]*53+[1]
        self.assertEqual(ah.generated_55sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_55"],rows[0]["target_D55"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(55,161)-ah.deficit(54,161),
                         -171027210300025930176114143142142857976214)
        self.assertEqual(ah.deficit(55,162)-ah.deficit(54,162),
                         1120284213783954272402904929177137483490931)
        for m in range(162,173):
            self.assertGreaterEqual(ah.deficit(55,m),ah.deficit(54,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(162,167)],
          [5845997313854255471414509820701402402909399438960,
           11691995747992724726783292044307733982956282377275,
           23383995198892511405481261649558541781610731188246,
           46767998896999134809255179517731277617608536103617,
           93536014792426493615095671472690943343991219652844])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(161)

if __name__=="__main__":
    unittest.main()
