import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_133_73set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7133",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7133Tests(unittest.TestCase):
    def test_seventy_two_generator_star_exception(self):
        counts=[0]*72; counts[0]=72
        self.assertEqual(ah.generated_73sets_upper_bound(*counts),
                         sum(ah.C(72,r) for r in range(2,72))+1)
    def test_direct_seventy_third_set_generator(self):
        counts=[0]*71+[1]
        self.assertEqual(ah.generated_73sets_upper_bound(*counts),1)
    def test_star_exception_choose_72(self):
        self.assertEqual(ah.C(7,72),0); self.assertEqual(ah.C(72,72),1)
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*([7]+[0]*71)),ah.deficit(73,7))
    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_73"],rows[0]["target_D73"])
    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(73,215)-ah.deficit(72,215),
          -74609855083077038331955634202741836009479932082888634900)
        self.assertEqual(ah.deficit(73,216)-ah.deficit(72,216),
          658539276509568776077476750298338317303960205492929266635)
        for m in range(216,227):
            self.assertGreaterEqual(ah.deficit(73,m),ah.deficit(72,m))
    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(216,221)],[
          105312286296647620716371267782864769721482902717994001286329233776,
          210624573251834517942311311643206289741304122739948208065587749307,
          421249148628506575579483028182754098783106869410736896775740583508,
          842498302111114782647417414588816063955932958004098393171436557512,
          1684996613930432828271737545624247860691304354373445985582783880608])
    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError): ah.universal_upper_bound(215)
if __name__=="__main__": unittest.main()
