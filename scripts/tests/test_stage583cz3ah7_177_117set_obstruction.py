import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_177_117set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7177",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7177Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(117,117),1-sum((116-r)*ah.C(117,r) for r in range(2,116)))
        self.assertEqual(ah.deficit(117,116),-sum((116-r)*ah.C(116,r) for r in range(2,116)))
    def test_delta_exact(self):
        expected=[
        -742815627960866105726245041140563929863087790202008451691388371218222642454239296602740142742,
        -581508325862143407256346144999830732871499207437636069753953951559853485406230483002818503829,
        -74924360243877331897506890697648227858761806018340771036350735664747796454972805553042306884,
        1076021491017771603956510028857296380470236463526159967211812610186318801577224491741481493965]
        self.assertEqual([ah.delta(m) for m in range(345,349)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (345,346,347)))
        self.assertGreater(ah.delta(348),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(348,361):
            self.assertGreater(ah.delta(m+1)*ah.C(m,116),ah.delta(m)*ah.C(m+1,116))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(348),573374653988826652114415453325410935878214052860453911436269680406514033685010457628727792833378513959608)
        with self.assertRaises(ValueError): ah.universal_bound(347)
if __name__=="__main__": unittest.main()
