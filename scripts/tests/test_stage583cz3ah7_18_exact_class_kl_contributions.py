import importlib.util,pathlib,unittest,math
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_18_exact_class_kl_contributions.py"
SPEC=importlib.util.spec_from_file_location("ah718",MODULE)
ah718=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah718)

class ExactClassKLTests(unittest.TestCase):
    def test_multiplicity_scales_class_total_not_per_component(self):
        m=[[0,0] for _ in range(30)]
        m[0][0]=10
        classes=[{"profile_id":"A","exact_class_label":"A","class_type":"repeat","multiplicity":3,"matrix":m,"C8_total":3}]
        d=ah718.decompose_group(classes,0)
        rec=d["class_contributions"][0]
        self.assertAlmostEqual(rec["class_total_KL_bits"],0.0)
        self.assertAlmostEqual(rec["per_component_KL_bits"],0.0)
        self.assertEqual(d["raw_decompositions"],30)

    def test_two_classes_reconcile_to_one_bit(self):
        a=[[0,0] for _ in range(30)];b=[[0,0] for _ in range(30)]
        a[0][0]=10;b[1][0]=10
        classes=[
          {"profile_id":"A","exact_class_label":"A","class_type":"singleton","multiplicity":1,"matrix":a,"C8_total":2.5},
          {"profile_id":"B","exact_class_label":"B","class_type":"singleton","multiplicity":1,"matrix":b,"C8_total":2.5}]
        d=ah718.decompose_group(classes,0)
        self.assertAlmostEqual(d["I_W_C_given_h_bits"],1.0)
        self.assertAlmostEqual(sum(x["class_total_KL_bits"] for x in d["class_contributions"]),1.0)
        self.assertAlmostEqual(d["class_contributions"][0]["class_total_KL_bits"],.5)

    def test_repeated_class_total_equals_multiplicity_times_per_component(self):
        a=[[0,0] for _ in range(30)];b=[[0,0] for _ in range(30)]
        a[0][0]=10;b[1][0]=10
        classes=[
          {"profile_id":"A","exact_class_label":"A","class_type":"repeat","multiplicity":3,"matrix":a,"C8_total":2.5},
          {"profile_id":"B","exact_class_label":"B","class_type":"singleton","multiplicity":1,"matrix":b,"C8_total":2.5}]
        d=ah718.decompose_group(classes,0)
        rec=next(x for x in d["class_contributions"] if x["profile_id"]=="A")
        self.assertAlmostEqual(rec["class_total_KL_bits"],3*rec["per_component_KL_bits"])

    def test_zero_holonomy_returns_zero(self):
        classes=[{"profile_id":"A","exact_class_label":"A","class_type":"singleton","multiplicity":1,
          "matrix":[[0,0] for _ in range(30)],"C8_total":0}]
        d=ah718.decompose_group(classes,1)
        self.assertEqual(d["raw_decompositions"],0)
        self.assertEqual(d["I_W_C_given_h_bits"],0.0)

if __name__=="__main__":unittest.main()
