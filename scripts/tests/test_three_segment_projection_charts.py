import unittest
from fractions import Fraction as F
from scripts.audit_three_segment_projection_charts import TripleChart, audit_three_segment_projection_charts

class TestThreeSegmentProjectionCharts(unittest.TestCase):
    def vertices(self):
        return (
            (F(-1,2),F(3,2),F(0)),
            (F(0),F(2),F(1)),
            (F(2),F(0),F(1)),
            (F(0),F(0),F(0)),
            (F(2),F(2),F(-1)),
            (F(5,2),F(1),F(2)),
        )

    def test_three_overlapping_triple_charts_cover_all_five_segments(self):
        charts=(
            TripleChart(1,(F(-9,4),F(-11,4),F(7,2))),
            TripleChart(2,(F(0),F(-1,2),F(-2))),
            TripleChart(3,(F(-8),F(16),F(9))),
        )
        report=audit_three_segment_projection_charts(self.vertices(),charts)
        self.assertTrue(report.certified,report.errors)
        self.assertEqual(report.products,((F(1),F(1),F(1)),(F(1),F(2),F(1)),(F(7),F(7),F(7))))
        self.assertEqual(report.segment_checks,9)

    def test_nonpositive_projection_is_rejected(self):
        charts=(
            TripleChart(1,(F(-9,4),F(-11,4),F(7,2))),
            TripleChart(2,(F(0),F(1,2),F(2))),
            TripleChart(3,(F(-8),F(16),F(9))),
        )
        self.assertFalse(audit_three_segment_projection_charts(self.vertices(),charts).certified)

    def test_missing_window_is_rejected(self):
        charts=(TripleChart(1,(F(1),F(0),F(0))),)
        self.assertFalse(audit_three_segment_projection_charts(self.vertices(),charts).certified)

if __name__=="__main__":
    unittest.main()
