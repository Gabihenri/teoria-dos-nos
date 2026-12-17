import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_207_147set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7207",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7207Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(147,147),1-sum((146-r)*ah.C(147,r) for r in range(2,146)))
        self.assertEqual(ah.deficit(147,146),-sum((146-r)*ah.C(146,r) for r in range(2,146)))
    def test_delta_exact(self):
        expected=[
        -3973951747990656997066477245758805307158074522744444304540224835253636870734445657223773019511393730693277514806568962,
        -3086906269907333963786027090249857051728744928573867762860351121362775666151938928479006189730297003601879998255441734,
        -327206221005687808313404947526636715076501733078910452749769918788996405853695125144816864173626173840674993277902584,
        5930553953142037558929967720434445174801872333373304241119783424175291989474903187345331323664100598658000906260722325,
        18446074301437488293416713056356608954558620466277733628858890110103868780132099812325627699339554143655352705337972142,
        41825254827230519904358042790527396181429852666333904014314850035753287095620900681173012493957237883629775448127233540]
        self.assertEqual([ah.delta(m) for m in range(435,441)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (435,436,437)))
        self.assertGreater(ah.delta(438),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(438,451):
            self.assertGreater(ah.delta(m+1)*ah.C(m,146),ah.delta(m)*ah.C(m+1,146))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(438),709803441694880831943807200720615670957389002335807873990613251711241588390096966022978808474388588730762800584738575839198810498076)
        with self.assertRaises(ValueError): ah.universal_bound(437)
if __name__=="__main__": unittest.main()
