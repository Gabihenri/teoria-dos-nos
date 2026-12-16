import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_41_removal_block_contrast.py"
s=importlib.util.spec_from_file_location("ah741",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH741Tests(unittest.TestCase):
 def test_equal_blocks_have_zero_block_effect(self):
  x=[[m.mp.mpf(j) for j in range(15)],[m.mp.mpf(j) for j in range(15)]]
  d=m.block_decomposition(x,80)
  self.assertLess(abs(m.mp.mpf(d["block_effects"]["A"])),m.mp.mpf("1e-70"))
  self.assertLess(abs(m.mp.mpf(d["sum_squares"]["share_block"])),m.mp.mpf("1e-70"))
 def test_constant_block_shift_recovered(self):
  x=[[m.mp.mpf(j+5) for j in range(15)],[m.mp.mpf(j) for j in range(15)]]
  d=m.block_decomposition(x,80)
  self.assertGreater(m.mp.mpf(d["sum_squares"]["share_block"]),0)
  self.assertLess(abs(m.mp.mpf(d["sum_squares"]["share_block_by_inserted_interaction"])),m.mp.mpf("1e-70"))
 def test_pure_block_column_interaction(self):
  x=[[m.mp.mpf((j+1)*(1 if j%2 else 2)) for j in range(15)],[m.mp.mpf((j+1)*(2 if j%2 else 1)) for j in range(15)]]
  d=m.block_decomposition(x,80)
  self.assertGreater(m.mp.mpf(d["sum_squares"]["share_block_by_inserted_interaction"]),0)
 def test_rejects_wrong_shape(self):
  with self.assertRaises(ValueError):m.block_decomposition([[m.mp.mpf(0)]*15],80)
if __name__=="__main__":unittest.main()
