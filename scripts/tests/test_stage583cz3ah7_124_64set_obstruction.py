import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_124_64set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7124",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7124Tests(unittest.TestCase):
    def test_sixty_three_generator_star_exception(self):
        counts=[0]*63
        counts[0]=63
        self.assertEqual(ah.generated_64sets_upper_bound(*counts),
                         sum(ah.C(63,r) for r in range(2,63))+1)

    def test_direct_sixty_four_set_generator(self):
        counts=[0]*62+[1]
        self.assertEqual(ah.generated_64sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_64"],rows[0]["target_D64"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(64,188)-ah.deficit(63,188),
                         -3493723984730723938965456517196352883852655713369)
        self.assertEqual(ah.deficit(64,189)-ah.deficit(63,189),
                         26866001579173239724417839970597370874287650583816)
        for m in range(189,200):
            self.assertGreaterEqual(ah.deficit(64,m),ah.deficit(63,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(189,194)],
          [784637496818724057443865523077197718642562747840694348177,
           1569275020503449694060970770572235407882496369969039291699,
           3138550128592352095103108592328903761949811130506341773173,
           6277100457679056116926782170673378420001993538128197245047,
           12554201316346816087294694313377898632208729630487421875715])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(188)

if __name__=="__main__":
    unittest.main()
