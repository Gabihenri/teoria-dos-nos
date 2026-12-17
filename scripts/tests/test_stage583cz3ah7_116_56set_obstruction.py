import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_116_56set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7116",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7116Tests(unittest.TestCase):
    def test_fifty_five_generator_star_exception(self):
        counts=[0]*55
        counts[0]=55
        self.assertEqual(ah.generated_56sets_upper_bound(*counts),
                         sum(ah.C(55,r) for r in range(2,55))+1)

    def test_direct_fifty_sixth_set_generator(self):
        counts=[0]*54+[1]
        self.assertEqual(ah.generated_56sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_56"],rows[0]["target_D56"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(56,164)-ah.deficit(55,164),
                         -1107085783403063489131210785233317292481643)
        self.assertEqual(ah.deficit(56,165)-ah.deficit(55,165),
                         7392128328595229167087403408821069781236790)
        for m in range(165,176):
            self.assertGreaterEqual(ah.deficit(56,m),ah.deficit(55,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(165,170)],
          [46767991504870806214026012430327868796538754866827,
           93535990401869941023281191948059146414147290979189,
           187072005194296434638376863420750089758138510640831,
           374144066352795085436171515296488757888392467778377,
           748288244633994603191178607502954672521015828541219])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(164)

if __name__=="__main__":
    unittest.main()
