import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_180_120set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7180",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7180Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(120,120),1-sum((119-r)*ah.C(120,r) for r in range(2,119)))
        self.assertEqual(ah.deficit(120,119),-sum((119-r)*ah.C(119,r) for r in range(2,119)))
    def test_delta_exact(self):
        expected=[
        -219811330725629893775936538211211717714843090368740210042464893558233403990839765878461255694941,
        -171918042977205387627606810000032440886390388520771351408005236421841824144480428785027231347836,
        -21683070502582599075164384135831651051187535560418230340389403363711210111992445519129634170427,
        319565737162084266153777332891839957824483137636379717171503157623432605063992180765947184048390]
        self.assertEqual([ah.delta(m) for m in range(354,358)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (354,355,356)))
        self.assertGreater(ah.delta(357),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(357,370):
            self.assertGreater(ah.delta(m+1)*ah.C(m,119),ah.delta(m)*ah.C(m+1,119))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(357),293567822844148868096377745308722566709796352138448667106721602031019789139044421429635273781319661412626331)
        with self.assertRaises(ValueError): ah.universal_bound(356)
if __name__=="__main__": unittest.main()
