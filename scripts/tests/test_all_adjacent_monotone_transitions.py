import unittest
from fractions import Fraction as F
from scripts.audit_all_adjacent_monotone_transitions import audit_all_adjacent_transitions

class TestAllAdjacentMonotoneTransitions(unittest.TestCase):
    def vertices(self):
        return (
            (F(-1,2),F(3,2),F(0)),
            (F(0),F(2),F(1)),
            (F(2),F(0),F(1)),
            (F(0),F(0),F(0)),
            (F(2),F(2),F(-1)),
            (F(5,2),F(1),F(2)),
        )

    def test_each_adjacent_pair_has_a_shared_rational_projection(self):
        directions=(
            (F(5,2),F(-3,2),F(1)),
            (F(0),F(-1),F(-1)),
            (F(0),F(2),F(-2)),
            (F(5,2),F(1),F(2)),
        )
        report=audit_all_adjacent_transitions(self.vertices(),directions)
        self.assertTrue(report.certified,report.errors)
        self.assertEqual(len(report.transitions),4)

    def test_missing_transition_is_rejected(self):
        report=audit_all_adjacent_transitions(self.vertices(),((F(0),F(1),F(0)),))
        self.assertFalse(report.certified)

    def test_bad_direction_is_rejected(self):
        directions=(
            (F(5,2),F(-3,2),F(1)),
            (F(0),F(-1),F(-1)),
            (F(0),F(-2),F(2)),
            (F(5,2),F(1),F(2)),
        )
        report=audit_all_adjacent_transitions(self.vertices(),directions)
        self.assertFalse(report.certified)

if __name__=="__main__":
    unittest.main()
