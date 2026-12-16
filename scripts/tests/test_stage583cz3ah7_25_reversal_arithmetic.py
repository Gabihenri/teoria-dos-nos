import importlib.util
import math
import pathlib
import unittest

P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_25_reversal_arithmetic.py"
s=importlib.util.spec_from_file_location("ah725",P)
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)

class AH725Tests(unittest.TestCase):
    def test_sign_is_sign_of_log_ratio_for_positive_weight(self):
        for ratio,expected in ((0.5,"-"),(1.0,"0"),(2.0,"+")):
            self.assertEqual(m.sign(math.log2(ratio)),expected)

    def test_log_factorization(self):
        # R14/R23 = (n14/n23)*(N14/N23)*(nw23/nw14)*(nc23/nc14)
        a={"n_joint":12,"N_total":100,"n_word":30,"n_component":20}
        b={"n_joint":8,"N_total":120,"n_word":24,"n_component":25}
        pieces=(m.log2ratio(a["n_joint"],b["n_joint"]),
          m.log2ratio(a["N_total"],b["N_total"]),
          -m.log2ratio(a["n_word"],b["n_word"]),
          -m.log2ratio(a["n_component"],b["n_component"]))
        direct=math.log2((a["n_joint"]*a["N_total"]/(a["n_word"]*a["n_component"]))/
          (b["n_joint"]*b["N_total"]/(b["n_word"]*b["n_component"])))
        self.assertAlmostEqual(sum(pieces),direct,places=12)

    def test_expected_reversal_cells_are_fixed(self):
        self.assertEqual(len(m.EXPECTED_REVERSALS),4)
        self.assertEqual(len({r for r,w in m.EXPECTED_REVERSALS}),3)

    def test_log_ratio_requires_positive_counts(self):
        with self.assertRaises(ValueError):m.log2ratio(0,1)
        with self.assertRaises(ValueError):m.log2ratio(1,0)

if __name__=="__main__":unittest.main()
