import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_195_135set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7195",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7195Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(135,135),1-sum((134-r)*ah.C(135,r) for r in range(2,134)))
        self.assertEqual(ah.deficit(135,134),-sum((134-r)*ah.C(134,r) for r in range(2,134)))
    def test_delta_exact(self):
        expected=[
        -505571187996830549302857156219620201121313578458671957619242966805868490181882132979704991457763555268225078,
        -393798322317723258342345908364103181754698546966709965601699076454188353644827151563630417863920699978609074,
        -44927106378679190052068172728041286230685984218371570738090655575987381913489353478202712357487823346281428,
        746692092975685715344408826577811236495827905146780433092886965337598605487184621159528023238709140445037263]
        self.assertEqual([ah.delta(m) for m in range(399,403)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (399,400,401)))
        self.assertGreater(ah.delta(402),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(402,415):
            self.assertGreater(ah.delta(m+1)*ah.C(m,134),ah.delta(m)*ah.C(m+1,134))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(402),10328999512341614126368933676545070362173265638961982129437375635683686340220182469342173839754472162287709319562588154684)
        with self.assertRaises(ValueError): ah.universal_bound(401)
if __name__=="__main__": unittest.main()
