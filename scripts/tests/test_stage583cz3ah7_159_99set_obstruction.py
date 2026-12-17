import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_159_99set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7159",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7159Tests(unittest.TestCase):
    def test_star_exception(self):
        counts=[0]*98; counts[0]=98
        self.assertEqual(ah.generated_99sets_upper_bound(*counts),sum(ah.C(98,r) for r in range(2,98))+1)
    def test_direct_generator(self):
        counts=[0]*97+[1]
        self.assertEqual(ah.generated_99sets_upper_bound(*counts),1)
    def test_star_leaf_choice(self):
        self.assertEqual(ah.C(97,98),0); self.assertEqual(ah.C(98,98),1)
    def test_small_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertEqual(row["minimum_missing_1_to_99"],-5343)
        self.assertEqual(row["target_D99"],-5400)
    def test_full_audit_size(self):
        rows=ah.audit_parameters(6,7)
        self.assertEqual(sum(x["parameter_vectors"] for x in rows),2178)
        self.assertEqual([x["minimum_missing_1_to_99"] for x in rows],[-5343,-11199])
        self.assertEqual([x["target_D99"] for x in rows],[-5400,-11319])
    def test_exact_threshold_and_monotonicity(self):
        expected=[
        -1132432464364793462703142776264941916089759045920886445489657254358296623073940,
        -892369303561084243330820283740319163994196203300323744274889435452627873695671,
        -132084081146074535461492697432997572895138833594036557260326823923491257675634,
        1598246361211679881775642781764615397449427320853992281124767312790159774982239]
        self.assertEqual([ah.deficit(99,m)-ah.deficit(98,m) for m in range(291,295)],expected)
        for m in range(294,307):
            self.assertGreaterEqual(ah.deficit(99,m),ah.deficit(98,m))
    def test_universal_bounds_and_domain(self):
        self.assertEqual(ah.universal_upper_bound(294),31828687117282105145629159406170249417995431507306648223974111909650179064299992781846024)
        with self.assertRaises(ValueError): ah.universal_upper_bound(293)
if __name__=="__main__": unittest.main()
