import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_191_131set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7191",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7191Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(131,131),1-sum((130-r)*ah.C(131,r) for r in range(2,130)))
        self.assertEqual(ah.deficit(131,130),-sum((130-r)*ah.C(130,r) for r in range(2,130)))
    def test_delta_exact(self):
        expected=[
        -254935869378394307648571707287269979392648266757222604938823378254775377379360294950270012525672243146734,
        -198775122282438271065636126949982274527791015205182678471638372163429110743116636310477889697739531304500,
        -23269664124417833412435579176465691716319577374725474197443401299586290081413632332756993295638062498164,
        375068236783997646953972856514175920153190268698996680142166779749115396622331538632099896978718515089961]
        self.assertEqual([ah.delta(m) for m in range(387,391)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (387,388,389)))
        self.assertGreater(ah.delta(390),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(390,403):
            self.assertGreater(ah.delta(m+1)*ah.C(m,130),ah.delta(m)*ah.C(m+1,130))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(390),2521728396566221613249684248065574658232162773386667041689976466226058551206875261419929268109376191883191243254773764)
        with self.assertRaises(ValueError): ah.universal_bound(389)
if __name__=="__main__": unittest.main()
