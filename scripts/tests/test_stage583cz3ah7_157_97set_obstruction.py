import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_157_97set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7157",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7157Tests(unittest.TestCase):
    def test_star_exception(self):
        counts=[0]*96; counts[0]=96
        self.assertEqual(ah.generated_97sets_upper_bound(*counts),sum(ah.C(96,r) for r in range(2,96))+1)
    def test_direct_generator(self):
        counts=[0]*95+[1]
        self.assertEqual(ah.generated_97sets_upper_bound(*counts),1)
    def test_star_leaf_choice(self):
        self.assertEqual(ah.C(95,96),0); self.assertEqual(ah.C(96,96),1)
    def test_small_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertEqual(row["minimum_missing_1_to_97"],-5229)
        self.assertEqual(row["target_D97"],-5286)
    def test_full_audit_size(self):
        rows=ah.audit_parameters(6,7)
        self.assertEqual(sum(x["parameter_vectors"] for x in rows),2178)
        self.assertEqual([x["minimum_missing_1_to_97"] for x in rows],[-5229,-10959])
        self.assertEqual([x["target_D97"] for x in rows],[-5286,-11079])
    def test_exact_threshold_and_monotonicity(self):
        expected=[
        -25640856428973599364004894243157254725414110730354417429111771796996469444802,
        -20222639266649012395271626267673349534492017245834880638179378295181769494889,
        -3043615177039998301435402453109344390785489626600494299800309114742509739664,
        36063073506833826443100214623632570875404082433742255990473757786888941494985]
        self.assertEqual([ah.deficit(97,m)-ah.deficit(96,m) for m in range(285,289)],expected)
        for m in range(288,301): self.assertGreaterEqual(ah.deficit(97,m),ah.deficit(96,m))
    def test_universal_bounds_and_domain(self):
        self.assertEqual(ah.universal_upper_bound(288),497323236117599585159542411209022204601959089281940713286816524112329821997252440470208)
        with self.assertRaises(ValueError): ah.universal_upper_bound(287)
if __name__=="__main__": unittest.main()
