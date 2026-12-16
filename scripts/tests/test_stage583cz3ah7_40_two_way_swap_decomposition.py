import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_40_two_way_swap_decomposition.py"
s=importlib.util.spec_from_file_location("ah740",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH740Tests(unittest.TestCase):
 def test_additive_matrix_has_zero_interaction(self):
  rows=list(range(6));cols=list(range(15))
  values=[[m.mp.mpf(r+2*c) for c in cols] for r in rows]
  d=m.two_way(values,rows,cols,80)
  self.assertLess(abs(m.mp.mpf(d["sum_squares"]["pair_interaction"])),m.mp.mpf("1e-70"))
 def test_pure_interaction_reconstructed(self):
  rows=list(range(6));cols=list(range(15))
  values=[[m.mp.mpf((r+1)*(c+1)) for c in cols] for r in rows]
  d=m.two_way(values,rows,cols,80)
  self.assertGreater(m.mp.mpf(d["sum_squares"]["pair_interaction"]),0)
  self.assertLess(abs(m.mp.mpf(d["sum_squares"]["identity_discrepancy"])),m.mp.mpf("1e-65"))
 def test_row_and_column_effects_sum_zero(self):
  rows=list(range(6));cols=list(range(15))
  values=[[m.mp.mpf((r+1)**2+(c+1)) for c in cols] for r in rows]
  d=m.two_way(values,rows,cols,80)
  with m.mp.workdps(80):
   self.assertLess(abs(sum(m.mp.mpf(x["effect"]) for x in d["row_marginals"].values())),m.mp.mpf("1e-70"))
   self.assertLess(abs(sum(m.mp.mpf(x["effect"]) for x in d["column_marginals"].values())),m.mp.mpf("1e-70"))
 def test_rejects_incomplete_grid(self):
  with self.assertRaises(ValueError):m.two_way([[m.mp.mpf(0)]*15]*5,list(range(5)),list(range(15)),80)
if __name__=="__main__":unittest.main()
