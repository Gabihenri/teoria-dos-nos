import unittest
from fractions import Fraction as F
from scripts.audit_r1_normal_frames import audit_r1_normal_frames

class TestR1NormalFrames(unittest.TestCase):
    def vertices(self):
        return (
            (F(-1,2),F(3,2),F(0)),
            (F(0),F(2),F(1)),
            (F(2),F(0),F(1)),
            (F(0),F(0),F(0)),
            (F(2),F(2),F(-1)),
            (F(5,2),F(1),F(2)),
        )

    def test_oriented_frames_are_exact_and_nondegenerate(self):
        report=audit_r1_normal_frames(self.vertices())
        self.assertTrue(report.certified,report.errors)
        self.assertEqual(report.tangent_first_dots,(F(0),)*5)
        self.assertEqual(report.tangent_second_dots,(F(0),)*5)
        self.assertTrue(all(x>0 for x in report.orientation_determinants))
        self.assertTrue(all(x>0 for x in report.adjacent_first_normal_dots))
        self.assertEqual(len(report.second_normals),5)

    def test_reference_parallel_to_segment_is_rejected(self):
        report=audit_r1_normal_frames(((F(0),F(0),F(0)),(F(0),F(0),F(1))))
        self.assertFalse(report.certified)

    def test_degenerate_segment_is_rejected(self):
        report=audit_r1_normal_frames(((F(0),F(0),F(0)),(F(0),F(0),F(0))))
        self.assertFalse(report.certified)

if __name__=="__main__":
    unittest.main()
