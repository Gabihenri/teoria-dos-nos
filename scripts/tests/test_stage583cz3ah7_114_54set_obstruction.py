import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_114_54set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7114",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7114Tests(unittest.TestCase):
    def test_fifty_three_generator_star_exception(self):
        counts=[0]*53
        counts[0]=53
        self.assertEqual(ah.generated_54sets_upper_bound(*counts),
                         sum(ah.C(53,r) for r in range(2,53))+1)

    def test_direct_fifty_fourth_set_generator(self):
        counts=[0]*52+[1]
        self.assertEqual(ah.generated_54sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_54"],rows[0]["target_D54"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(54,158)-ah.deficit(53,158),
                         -26440197155744980926672628854671722488233)
        self.assertEqual(ah.deficit(54,159)-ah.deficit(53,159),
                         169838623891146582951622624614426625642556)
        for m in range(159,170):
            self.assertGreaterEqual(ah.deficit(54,m),ah.deficit(53,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(159,164)],
          [730749417335002204617853302708812212226674378391,
           1461499004508628300382289557040249038879974407447,
           2922998571413522585694289822293629630383270727187,
           5845998434138469255368782223606331580046882929891,
           11691999450899786678697969605250807798654448802495])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(158)

if __name__=="__main__":
    unittest.main()
