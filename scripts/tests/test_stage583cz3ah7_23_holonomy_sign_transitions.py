import importlib.util
import pathlib
import unittest

P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_23_holonomy_sign_transitions.py"
s=importlib.util.spec_from_file_location("ah723",P)
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)

def row(pid,vec):
    return {"profile_id":pid,"exact_class_label":pid,"class_type":"synthetic",
            "multiplicity":1,"contribution_by_D8_bits":vec,
            "class_total_KL_bits":sum(vec)}

def group(a,b):
    return {"holonomy_strata":{
      "{1,4}":{"class_contributions":a,"I_W_C_given_h_bits":sum(x["class_total_KL_bits"] for x in a)},
      "{2,3}":{"class_contributions":b,"I_W_C_given_h_bits":sum(x["class_total_KL_bits"] for x in b)}}}

class AH723Tests(unittest.TestCase):
    def test_sign_and_zero_tolerance(self):
        self.assertEqual(m.sign(1.0),"+")
        self.assertEqual(m.sign(-1.0),"-")
        self.assertEqual(m.sign(1e-16),"0")
        self.assertEqual(m.sign(-1e-16),"0")

    def test_detects_both_directions_of_sign_reversal(self):
        x=[0.0]*30;y=[0.0]*30;z=[0.0]*30;w=[0.0]*30
        x[3]=-0.25;y[3]=0.5
        z[7]=0.75;w[7]=-0.125
        out=m.inspect_group("synthetic",group([row("A",x),row("B",z)],
                                                [row("A",y),row("B",w)]),
                            [f"w{i}" for i in range(30)])
        self.assertEqual(out["negative_to_positive_count"],1)
        self.assertEqual(out["positive_to_negative_count"],1)
        self.assertEqual(out["classes_with_sign_reversal"],2)
        self.assertEqual(out["transition_counts"]["->+"],1)
        self.assertEqual(out["transition_counts"]["+>-"],1)

    def test_distinguishes_sign_reversal_from_disappearance(self):
        x=[0.0]*30;y=[0.0]*30;x[2]=-0.5;y[2]=0.0
        out=m.inspect_group("synthetic",group([row("A",x)],[row("A",y)]),
                            [f"w{i}" for i in range(30)])
        self.assertEqual(out["sign_reversal_count"],0)
        self.assertEqual(out["transition_counts"]["->0"],1)

    def test_rejects_different_class_partitions(self):
        x=[0.0]*30
        with self.assertRaises(ValueError):
            m.inspect_group("synthetic",group([row("A",x)],[row("B",x)]),
                            [f"w{i}" for i in range(30)])

    def test_rejects_nonfinite_terms(self):
        x=[0.0]*30;x[0]=float("nan")
        with self.assertRaises(ValueError):
            m.inspect_group("synthetic",group([row("A",x)],[row("A",[0.0]*30)]),
                            [f"w{i}" for i in range(30)])

if __name__=="__main__":unittest.main()
