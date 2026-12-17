import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_189_129set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7189",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7189Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(129,129),1-sum((128-r)*ah.C(129,r) for r in range(2,128)))
        self.assertEqual(ah.deficit(129,128),-sum((128-r)*ah.C(128,r) for r in range(2,128)))
    def test_delta_exact(self):
        expected=[
        -5727781469122809232827560061237860582185893850211781052894509238200256800817754249727138182627122925098,
        -4468340634090576117908751250251551670117467630117878130945874948854245530800400899828990332187329276127,
        -530007503811935930812422471559378153447060403993956959875747291337863020470058167982833374196510107156,
        8409855732827333564307348148309028241752220574190348235166531882735893193627750755009572699072364651831]
        self.assertEqual([ah.delta(m) for m in range(381,385)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (381,382,383)))
        self.assertGreater(ah.delta(384),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(384,397):
            self.assertGreater(ah.delta(m+1)*ah.C(m,128),ah.delta(m)*ah.C(m+1,128))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(384),39402006196326638251791112300999623728720138866824222936237066913381626118205964144794098809383112968909474696492800)
        with self.assertRaises(ValueError): ah.universal_bound(383)
if __name__=="__main__": unittest.main()
