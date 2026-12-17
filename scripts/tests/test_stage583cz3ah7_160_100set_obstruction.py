import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_160_100set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7160",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7160Tests(unittest.TestCase):
    def test_deficit_formula(self):
        self.assertEqual(ah.deficit(100,100),1-sum((99-r)*ah.C(100,r) for r in range(2,99)))
        self.assertEqual(ah.deficit(100,99),-sum((99-r)*ah.C(99,r) for r in range(2,99)))
    def test_delta_exact(self):
        expected=[
        -7527584803957081986447635283725376264425127120552128157537795394331837447653381,
        -5929338442745402104671992501960760866975699799698135876413028081541677672671436,
        -870431196818213388422078761800919528837140169948085918518072495324215832373747,
        10641830717456543589880021084270108604941788661817012199595186858298415908243130]
        self.assertEqual([ah.delta(m) for m in range(294,298)],expected)
    def test_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (294,295,296)))
        self.assertGreater(ah.delta(297),0)
    def test_normalized_monotonicity(self):
        vals=[ah.delta(m)/ah.C(m,100) for m in range(297,307)]
        self.assertTrue(all(a<b for a,b in zip(vals,vals[1:])))
    def test_bound(self):
        self.assertEqual(ah.universal_bound(297),254629496955638072298552585597386472713142515853365154504657050236008485433319720867865111)
        with self.assertRaises(ValueError): ah.universal_bound(296)
if __name__=="__main__": unittest.main()
