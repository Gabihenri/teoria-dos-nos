import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_163_103set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7163",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7163Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(103,103),1-sum((102-r)*ah.C(103,r) for r in range(2,102)))
        self.assertEqual(ah.deficit(103,102),-sum((102-r)*ah.C(102,r) for r in range(2,102)))
    def test_delta_exact(self):
        expected=[
        -2213008661930192216177948615601913187246801443352508430847869914502046103121018968,
        -1741031526738554600715277306057123281885150851804496939072369775244357472164645139,
        -249446489813599225910758741838611949303096085352526327738781149130460056568785622,
        3143772236816288774287612099207265845528651598635671246765605112136620801026051651]
        self.assertEqual([ah.delta(m) for m in range(303,307)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (303,304,305)))
        self.assertGreater(ah.delta(306),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(306,316):
            self.assertGreater(ah.delta(m+1)*ah.C(m,102),ah.delta(m)*ah.C(m+1,102))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(306),130370302459963567560193403015302810639755558365704119334755303329324725973546623425721236400)
        with self.assertRaises(ValueError): ah.universal_bound(305)
if __name__=="__main__": unittest.main()
