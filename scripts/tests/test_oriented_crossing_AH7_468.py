import copy,json,unittest
from scripts.verify_oriented_crossing_AH7_468 import FIXTURES,validate_crossing,validate_diagram

class OrientedCrossingTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.cases=json.loads(FIXTURES.read_text())["cases"]
 def case(self,name): return copy.deepcopy(next(x["crossing"] for x in self.cases if x["name"]==name))
 def test_positive_sign(self): self.assertEqual(validate_crossing(self.case("positive_local_crossing"))["sign"],1)
 def test_negative_sign(self): self.assertEqual(validate_crossing(self.case("negative_local_crossing"))["sign"],-1)
 def test_wrong_sign_rejected(self):
  with self.assertRaisesRegex(ValueError,"disagrees"): validate_crossing(self.case("wrong_declared_sign"))
 def test_non_opposite_strands_rejected(self):
  with self.assertRaisesRegex(ValueError,"opposite"): validate_crossing(self.case("non_opposite_strands"))
 def test_bad_partition_rejected(self):
  with self.assertRaisesRegex(ValueError,"partition"): validate_crossing(self.case("over_under_partition_failure"))
 def test_duplicate_crossing_ids_rejected(self):
  c=self.case("positive_local_crossing")
  with self.assertRaisesRegex(ValueError,"unique"): validate_diagram([c,c])
 def test_dart_outside_strand_rejected(self):
  c=self.case("positive_local_crossing"); c["over_outgoing"]="b"
  with self.assertRaisesRegex(ValueError,"belong"): validate_crossing(c)

if __name__=="__main__": unittest.main()
