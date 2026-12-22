import unittest
from fractions import Fraction as F
from scripts.audit_projection_chart_direction_homotopy import audit_projection_direction_homotopy

class TestProjectionChartDirectionHomotopy(unittest.TestCase):
    def test_first_overlap_has_positive_convex_direction_homotopy(self):
        d2=(F(2),F(-2),F(0))
        d3=(F(-2),F(0),F(-1))
        report=audit_projection_direction_homotopy(
            (d2,d3),
            (F(-9,4),F(-11,4),F(7,2)),
            (F(0),F(-1,2),F(-2)),
        )
        self.assertTrue(report.certified,report.errors)
        self.assertEqual(report.overlap_products_start,(F(1),F(1)))
        self.assertEqual(report.overlap_products_end,(F(1),F(2)))

    def test_second_overlap_has_positive_convex_direction_homotopy(self):
        d3=(F(-2),F(0),F(-1))
        d4=(F(2),F(2),F(-1))
        report=audit_projection_direction_homotopy(
            (d3,d4),
            (F(0),F(-1,2),F(-2)),
            (F(-8),F(16),F(9)),
        )
        self.assertTrue(report.certified,report.errors)
        self.assertEqual(report.overlap_products_start,(F(2),F(1)))
        self.assertEqual(report.overlap_products_end,(F(7),F(7)))

    def test_nonpositive_endpoint_direction_is_rejected(self):
        report=audit_projection_direction_homotopy(
            ((F(1),F(0),F(0)),),
            (F(1),F(0),F(0)),
            (F(-1),F(0),F(0)),
        )
        self.assertFalse(report.certified)

if __name__=="__main__":
    unittest.main()
