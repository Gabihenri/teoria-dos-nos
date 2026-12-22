import unittest
from fractions import Fraction as F
from scripts.audit_r1_piecewise_normal_field import audit_piecewise_normal_field

class TestR1PiecewiseNormalField(unittest.TestCase):
    def vertices(self):
        return (
            (F(-1,2),F(3,2),F(0)),
            (F(0),F(2),F(1)),
            (F(2),F(0),F(1)),
            (F(0),F(0),F(0)),
            (F(2),F(2),F(-1)),
            (F(5,2),F(1),F(2)),
        )

    def test_vertical_reference_generates_nonzero_orthogonal_normals(self):
        report=audit_piecewise_normal_field(self.vertices())
        self.assertTrue(report.certified,report.errors)
        self.assertEqual(report.tangent_orthogonality,(F(0),)*5)
        self.assertTrue(all(x>0 for x in report.squared_norms))
        self.assertTrue(all(x>0 for x in report.adjacent_dots))
        self.assertEqual(len(report.normals),5)

    def test_parallel_reference_is_rejected(self):
        vertices=((F(0),F(0),F(0)),(F(0),F(0),F(1)))
        report=audit_piecewise_normal_field(vertices)
        self.assertFalse(report.certified)

    def test_degenerate_segment_is_rejected(self):
        vertices=((F(0),F(0),F(0)),(F(0),F(0),F(0)))
        report=audit_piecewise_normal_field(vertices)
        self.assertFalse(report.certified)

if __name__=="__main__":
    unittest.main()
