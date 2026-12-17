import importlib.util, pathlib, unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_143_83set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7143",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7143Tests(unittest.TestCase):
    def test_eighty_two_generator_star_exception(self):
        counts=[0]*82
        counts[0]=82
        self.assertEqual(ah.generated_83sets_upper_bound(*counts),
                         sum(ah.C(82,r) for r in range(2,82))+1)

    def test_direct_eighty_third_set_generator(self):
        counts=[0]*81+[1]
        self.assertEqual(ah.generated_83sets_upper_bound(*counts),1)

    def test_star_exception_choose_82(self):
        self.assertEqual(ah.C(7,82),0)
        self.assertEqual(ah.C(82,82),1)
        counts=[7]+[0]*81
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*counts),ah.deficit(83,7))

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(6,6)
        self.assertEqual(rows[0]["parameter_vectors"],462)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_83"],rows[0]["target_D83"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(83,245)-ah.deficit(82,245),
          -10816250601482995198184969669439974069854606364687165828246190580)
        self.assertEqual(ah.deficit(83,246)-ah.deficit(82,246),
          109103480214468015992916615067305721691411305091039481356635401425)
        for m in range(246,257):
            self.assertGreaterEqual(ah.deficit(83,m),ah.deficit(82,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(246,251)],[
          113078211258884047771725433796379272118881095671961891415435198966539997924,
          226156422626871575757918883585675159305067913035335087921909879289715416953,
          452312845602686093362207805546470103150932939284613303846312534305829439100,
          904625692001111971659901747170918499438999076052527311884405201319736560658,
          1809251385593703513190775766497793585152264547071656032152370668055628466224])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(245)

if __name__=="__main__":
    unittest.main()
