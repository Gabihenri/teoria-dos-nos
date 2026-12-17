import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_199_139set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7199",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7199Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(139,139),1-sum((138-r)*ah.C(139,r) for r in range(2,138)))
        self.assertEqual(ah.deficit(139,138),-sum((138-r)*ah.C(138,r) for r in range(2,138)))
    def test_delta_exact(self):
        expected=[
        -1003968177312814174689376701554622963960982319933993841105844865664915795313075147045083080685122328030630592658,
        -781257799411015336916991502092747845643174087358743595458585904770680581322183286355029592807812463251873746602,
        -86919789337591079281440221064919895961204502793958537655043994819112357291857354646186875403297733985593844216,
        1488217883098654802937665474494154217539275548515039289591526885308017348899702491781387878605289433419714467161]
        self.assertEqual([ah.delta(m) for m in range(411,415)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (411,412,413)))
        self.assertGreater(ah.delta(414),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(414,427):
            self.assertGreater(ah.delta(m+1)*ah.C(m,138),ah.delta(m)*ah.C(m+1,138))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(414),42307582002563915401993992145156507798510940764071351812831956619365574567838888627505833153200604441440182482311482980856588)
        with self.assertRaises(ValueError): ah.universal_bound(413)
if __name__=="__main__": unittest.main()
