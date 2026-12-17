import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_196_136set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7196",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7196Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(136,136),1-sum((135-r)*ah.C(136,r) for r in range(2,135)))
        self.assertEqual(ah.deficit(136,135),-sum((135-r)*ah.C(135,r) for r in range(2,135)))
    def test_delta_exact(self):
        expected=[
        -3374528677915046225468276947412695028219789119124990118092964102662505493339943539411614698297826207953435887,
        -2627836584939360510123868120834883791723961213978209685000077137324906887852758918252086675059117067508399026,
        -297906093254944983986505295645367509775105530101125244245234930160136307564226347817097180628013999480724785,
        4988587160021723931607483745680986996519913549649623563939792449643936577610622847385077309210651187162826316]
        self.assertEqual([ah.delta(m) for m in range(402,406)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (402,403,404)))
        self.assertGreater(ah.delta(405),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(405,418):
            self.assertGreater(ah.delta(m+1)*ah.C(m,135),ah.delta(m)*ah.C(m+1,135))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(405),82631996098740857546399995931258201763638460756715513164017447501327617188967299826627480748009102486564119613198021832977)
        with self.assertRaises(ValueError): ah.universal_bound(404)
if __name__=="__main__": unittest.main()
