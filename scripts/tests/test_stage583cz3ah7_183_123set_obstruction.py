import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_183_123set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7183",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7183Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(123,123),1-sum((122-r)*ah.C(123,r) for r in range(2,122)))
        self.assertEqual(ah.deficit(123,122),-sum((122-r)*ah.C(122,r) for r in range(2,122)))
    def test_delta_exact(self):
        expected=[
        -65108442512277761781417414810975925389798201105327643381037928175410502631135626943503206240907188,
        -50877103423103361098307321879307783966730420191670632883983167259586299407361584049959555212936739,
        -6284188654707260586406336921186013156987394251406012836972156571372820529807069519142065646133042,
        94982723431009255023872610094855712863225235689028614202021350286102874600862330041912230882441551]
        self.assertEqual([ah.delta(m) for m in range(363,367)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (363,364,365)))
        self.assertGreater(ah.delta(366),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(366,379):
            self.assertGreater(ah.delta(m+1)*ah.C(m,122),ah.delta(m)*ah.C(m+1,122))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(366),150306725296758655569052472402975996647658989524980009626595088611950774505627456277040273415289864985215518280)
        with self.assertRaises(ValueError): ah.universal_bound(365)
if __name__=="__main__": unittest.main()
