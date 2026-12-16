import importlib.util,pathlib,unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_19_class_mass_divergence.py"
SPEC=importlib.util.spec_from_file_location("ah719",MODULE)
ah719=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah719)

class MassDivergenceTests(unittest.TestCase):
    def test_mass_divergence_product(self):
        a=[[0,0] for _ in range(30)];b=[[0,0] for _ in range(30)]
        a[0][0]=10;b[1][0]=10
        classes=[
          {"profile_id":"A","exact_class_label":"A","class_type":"singleton","multiplicity":1,"matrix":a,"C8_total":2.5},
          {"profile_id":"B","exact_class_label":"B","class_type":"singleton","multiplicity":1,"matrix":b,"C8_total":2.5}]
        r=ah719.decompose_mass_divergence(classes,0)
        self.assertAlmostEqual(r["class_mass_sum"],1.0)
        for x in r["class_decompositions"]:
            self.assertAlmostEqual(x["class_mass_share"]*x["divergence_intensity_bits"],x["class_total_KL_bits"])
            self.assertAlmostEqual(x["per_component_mass_share"]*x["divergence_intensity_bits"],x["per_component_KL_bits"])
        self.assertAlmostEqual(r["divergence_mean_bits"],1.0)

    def test_multiplicity_changes_class_mass_not_divergence(self):
        a=[[0,0] for _ in range(30)];b=[[0,0] for _ in range(30)]
        a[0][0]=10;b[1][0]=10
        one=ah719.decompose_mass_divergence([
          {"profile_id":"A","exact_class_label":"A","class_type":"repeat","multiplicity":1,"matrix":a,"C8_total":2.5},
          {"profile_id":"B","exact_class_label":"B","class_type":"singleton","multiplicity":1,"matrix":b,"C8_total":2.5}],0)
        many=ah719.decompose_mass_divergence([
          {"profile_id":"A","exact_class_label":"A","class_type":"repeat","multiplicity":3,"matrix":a,"C8_total":2.5},
          {"profile_id":"B","exact_class_label":"B","class_type":"singleton","multiplicity":1,"matrix":b,"C8_total":2.5}],0)
        x=next(x for x in one["class_decompositions"] if x["profile_id"]=="A")
        y=next(x for x in many["class_decompositions"] if x["profile_id"]=="A")
        self.assertAlmostEqual(x["divergence_intensity_bits"],y["divergence_intensity_bits"])
        self.assertGreater(y["class_mass_share"],x["class_mass_share"])

    def test_zero_mass_divergence_null(self):
        z=[[0,0] for _ in range(30)]
        r=ah719.decompose_mass_divergence([
          {"profile_id":"Z","exact_class_label":"Z","class_type":"singleton","multiplicity":1,"matrix":z,"C8_total":0}],0)
        self.assertIsNone(r["class_decompositions"][0]["divergence_intensity_bits"])

if __name__=="__main__":unittest.main()
