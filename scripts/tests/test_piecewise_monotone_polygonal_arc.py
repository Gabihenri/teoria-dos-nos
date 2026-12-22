import unittest
from fractions import Fraction as F
from scripts.verify_piecewise_monotone_polygonal_arc import MonotoneBlock, audit_piecewise_monotone_arc

class TestPiecewiseMonotonePolygonalArc(unittest.TestCase):
    def vertices(self):
        return (
            (F(-1,2),F(3,2),F(0)),
            (F(0),F(2),F(1)),
            (F(2),F(0),F(1)),
            (F(0),F(0),F(0)),
            (F(2),F(2),F(-1)),
            (F(5,2),F(1),F(2)),
        )

    def test_two_exact_monotone_blocks_cover_all_five_segments(self):
        blocks=(
            MonotoneBlock(1,2,(F(2),F(0),F(1))),
            MonotoneBlock(3,5,(F(-1),F(2),F(1))),
        )
        report=audit_piecewise_monotone_arc(self.vertices(),blocks)
        self.assertTrue(report.certified,report.errors)
        self.assertEqual((report.blocks_checked,report.segment_checks),(2,5))

    def test_wrong_direction_is_rejected(self):
        blocks=(
            MonotoneBlock(1,2,(F(2),F(0),F(1))),
            MonotoneBlock(3,5,(F(1),F(0),F(0))),
        )
        report=audit_piecewise_monotone_arc(self.vertices(),blocks)
        self.assertFalse(report.certified)

    def test_gap_in_partition_is_rejected(self):
        blocks=(
            MonotoneBlock(1,2,(F(2),F(0),F(1))),
            MonotoneBlock(4,5,(F(-1),F(2),F(1))),
        )
        report=audit_piecewise_monotone_arc(self.vertices(),blocks)
        self.assertFalse(report.certified)

if __name__=="__main__":
    unittest.main()
