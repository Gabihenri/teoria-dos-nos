import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_146_86set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7146",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7146Tests(unittest.TestCase):
    def test_eighty_five_generator_star_exception(self):
        counts=[0]*85; counts[0]=85
        self.assertEqual(ah.generated_86sets_upper_bound(*counts),sum(ah.C(85,r) for r in range(2,85))+1)
    def test_direct_eighty_sixth_set_generator(self):
        counts=[0]*84+[1]
        self.assertEqual(ah.generated_86sets_upper_bound(*counts),1)
    def test_star_exception_choose_85(self):
        self.assertEqual(ah.C(84,85),0); self.assertEqual(ah.C(85,85),1)
        counts=[7]+[0]*84
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*counts),ah.deficit(86,7))
    def test_small_parameter_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertGreaterEqual(row["minimum_missing_1_to_86"],row["target_D86"])
    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(86,254)-ah.deficit(85,254),-3057857256884137202558987604017630558696862307819715782817833805111)
        self.assertEqual(ah.deficit(86,255)-ah.deficit(85,255),31999794824643625159024615366534063002006550964571981106767198005349)
        for m in range(255,266): self.assertGreaterEqual(ah.deficit(86,m),ah.deficit(85,m))
    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(255,260)],[
        57896044358740230876633830286830007585136394843586985855052950464440691342353,
        115792088749480256577911285732684630536806852689180522674677882035648580711220,
        231584177601075612143521721347561082381251155501774422858711138957234423069956,
        463168355434912329837393339794068682193829102988874052632431628984984110927123,
        926336711335346870775486473786030399250311789948398519094881960110998751407163])
    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError): ah.universal_upper_bound(254)
if __name__=="__main__": unittest.main()
