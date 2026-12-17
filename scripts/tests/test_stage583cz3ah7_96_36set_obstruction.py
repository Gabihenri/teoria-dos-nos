import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_96_36set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah796",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH796Tests(unittest.TestCase):
    def test_thirty_five_generator_star_exception(self):
        counts=[0]*35
        counts[0]=35
        self.assertEqual(ah.generated_36sets_upper_bound(*counts),2**35-36)

    def test_direct_thirty_six_set_generator(self):
        counts=[0]*34+[1]
        self.assertEqual(ah.generated_36sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],36)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_36"],rows[0]["target_D36"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(36,104)-ah.deficit(35,104),-79191488215308414967032320)
        self.assertEqual(ah.deficit(36,105)-ah.deficit(35,105),326989196728577032119702966)
        for m in range(105,117):
            self.assertGreaterEqual(ah.deficit(36,m),ah.deficit(35,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(105,110)],
          [40562047505215805053370656433552,
           81124421999628338683773432573535,
           162249983349823293715473158324105,
           324502607720852741778555083980239,
           649010497484117792252327702620931])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(104)

if __name__=="__main__":
    unittest.main()
