import unittest
from fractions import Fraction as F
from scripts.audit_normal_frame_transitions import audit_normal_frame_transitions

class TestNormalFrameTransitions(unittest.TestCase):
    def vertices(self):
        return (
            (F(-1,2),F(3,2),F(0)),
            (F(0),F(2),F(1)),
            (F(2),F(0),F(1)),
            (F(0),F(0),F(0)),
            (F(2),F(2),F(-1)),
            (F(5,2),F(1),F(2)),
        )

    def test_all_adjacent_frame_transitions_are_exact_and_orientation_preserving(self):
        report=audit_normal_frame_transitions(self.vertices())
        self.assertTrue(report.certified,report.errors)
        self.assertEqual(len(report.matrices),4)
        self.assertTrue(all(x>0 for x in report.determinants))

    def test_degenerate_arc_is_rejected(self):
        report=audit_normal_frame_transitions(((F(0),F(0),F(0)),(F(0),F(0),F(0))))
        self.assertFalse(report.certified)

if __name__=="__main__":
    unittest.main()
