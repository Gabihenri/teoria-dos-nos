import unittest
from fractions import Fraction as F
from scripts.verify_monotone_block_transition import audit_transition_projection

class TestMonotoneBlockTransition(unittest.TestCase):
    def vertices(self):
        return (
            (F(-1,2),F(3,2),F(0)),
            (F(0),F(2),F(1)),
            (F(2),F(0),F(1)),
            (F(0),F(0),F(0)),
            (F(2),F(2),F(-1)),
            (F(5,2),F(1),F(2)),
        )

    def test_shared_direction_exists_at_block_joint(self):
        report=audit_transition_projection(
            self.vertices(),2,3,(F(0),F(-1),F(-1))
        )
        self.assertTrue(report.certified,report.errors)
        self.assertEqual(report.left_dot,F(2))
        self.assertEqual(report.right_dot,F(1))

    def test_direction_that_fails_on_right_segment_is_rejected(self):
        report=audit_transition_projection(
            self.vertices(),2,3,(F(2),F(0),F(1))
        )
        self.assertFalse(report.certified)

    def test_nonconsecutive_segments_are_rejected(self):
        report=audit_transition_projection(
            self.vertices(),1,3,(F(0),F(-1),F(-1))
        )
        self.assertFalse(report.certified)

if __name__=="__main__":
    unittest.main()
