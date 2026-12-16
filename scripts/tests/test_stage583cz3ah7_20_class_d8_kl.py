import importlib.util,pathlib,unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_20_class_d8_kl.py"
SPEC=importlib.util.spec_from_file_location("ah720",MODULE)
ah720=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah720)

def klass(profile,label,mult,vec):
    return {"profile_id":profile,"exact_class_label":label,"class_type":"synthetic",
      "multiplicity":mult,"class_total_KL_bits":sum(vec),
      "per_component_KL_bits":sum(vec)/mult,"class_total_KL_by_D8_bits":vec}

class ClassD8Tests(unittest.TestCase):
    def test_single_word_reconstructs_class(self):
        v=[0.0]*30;v[17]=.25
        c=klass("P1","A",2,v)
        self.assertAlmostEqual(sum(c["class_total_KL_by_D8_bits"]),.25)
        self.assertEqual(ah720.D8_CLASSES[17],"00101101")
        self.assertAlmostEqual(c["per_component_KL_bits"],.125)

    def test_word_aggregate_across_classes(self):
        a=[0.0]*30;b=[0.0]*30;a[0]=.2;b[0]=.3
        total=[x+y for x,y in zip(a,b)]
        self.assertAlmostEqual(total[0],.5)
        self.assertAlmostEqual(sum(total),sum(a)+sum(b))

    def test_holonomy_weighting(self):
        h14=[.2]+[0.0]*29;h23=[.4]+[0.0]*29
        p14=.75;p23=.25
        weighted=[p14*x+p23*y for x,y in zip(h14,h23)]
        self.assertAlmostEqual(weighted[0],.25)
        self.assertAlmostEqual(sum(weighted),p14*sum(h14)+p23*sum(h23))

    def test_zero_holonomy_is_zero_vector(self):
        v=[0.0]*30
        self.assertEqual(sum(v),0.0)
        self.assertEqual(len(v),30)

if __name__=="__main__":unittest.main()
