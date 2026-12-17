import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_187_127set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7187",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7187Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(127,127),1-sum((126-r)*ah.C(127,r) for r in range(2,126)))
        self.assertEqual(ah.deficit(127,126),-sum((126-r)*ah.C(126,r) for r in range(2,126)))
    def test_delta_exact(self):
        expected=[
        -128736745946120073927384753237540898622570326949861866379330388878171898587622066765685406401056717768,
        -100484118603528604431462821116490762568141140793154334287071309624995735823897955856237396329655855911,
        -12078623266079479816003038409524792212916467416484368333126171194353484229856190733754265959650751942,
        188625774749958382551330043623509743199990507224871187210828935251658134896552383897962499651730912123]
        self.assertEqual([ah.delta(m) for m in range(375,379)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (375,376,377)))
        self.assertGreater(ah.delta(378),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(378,391):
            self.assertGreater(ah.delta(m+1)*ah.C(m,126),ah.delta(m)*ah.C(m+1,126))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(378),615656346817141831160333987107927582864770802282195129292215054031365505109155376790386030200123769376687567508848)
        with self.assertRaises(ValueError): ah.universal_bound(377)
if __name__=="__main__": unittest.main()
