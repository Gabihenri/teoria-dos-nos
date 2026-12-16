import importlib.util,pathlib,unittest,itertools
from fractions import Fraction
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_43_pairwise_zero_mass_cancellation.py"
s=importlib.util.spec_from_file_location("ah743",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH743Tests(unittest.TestCase):
 def test_pairwise_identity_when_ratio_independent_of_added_class(self):
  q=("a","b","c","d","e","f");added="f"
  cache={E:Fraction(2,3) for k in range(6) for E in itertools.combinations(q,k)}
  z=m.pairwise_compare(q,added,cache)
  self.assertEqual(z["equal_pairs"],32);self.assertEqual(z["unequal_pairs"],0)
 def test_pairwise_nonidentity(self):
  q=("a","b","c","d","e","f");added="f"
  cache={E:(Fraction(2,3) if "f" not in E else Fraction(3,4)) for k in range(7) for E in itertools.combinations(q,k)}
  z=m.pairwise_compare(q,added,cache)
  self.assertEqual(z["equal_pairs"],0);self.assertEqual(z["unequal_pairs"],32)
 def test_ratio_fraction_is_exact(self):
  self.assertEqual(m.ratio_from_counts((3,12,2,6)),Fraction(3,1))
 def test_support_summary_identifies_single_holonomy_cell(self):
  matrix=[[0,0] for _ in range(30)];matrix[0][0]=5
  x=m.support_summary([{"profile_id":"PX","matrix":matrix}],["W"+str(i) for i in range(30)])["PX"]
  self.assertEqual(x["support_cell_count"],1)
  self.assertEqual(x["support_cells"][0]["holonomy"],"{1,4}")
  self.assertEqual(x["mass_h23"],0)
if __name__=="__main__":unittest.main()
