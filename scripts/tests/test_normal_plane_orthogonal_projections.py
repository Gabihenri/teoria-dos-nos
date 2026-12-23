import unittest
from fractions import Fraction as F
from scripts.audit_normal_plane_orthogonal_projections import audit_normal_plane_orthogonal_projections

class TestNormalPlaneOrthogonalProjections(unittest.TestCase):
    def vertices(self):
        return (
            (F(-1,2),F(3,2),F(0)),
            (F(0),F(2),F(1)),
            (F(2),F(0),F(1)),
            (F(0),F(0),F(0)),
            (F(2),F(2),F(-1)),
            (F(5,2),F(1),F(2)),
        )

    def test_exact_projection_diagnostics_for_all_four_vertices(self):
        report=audit_normal_plane_orthogonal_projections(self.vertices())
        self.assertTrue(report.certified,report.errors)
        self.assertEqual(tuple(p.tangent_dot for p in report.projections),
                         (F(0),F(-4),F(-3),F(-4)))
        self.assertEqual(tuple(p.determinant for p in report.projections),
                         (F(0),F(-1),F(-3,10),F(-128,45)))
        self.assertEqual(tuple(p.rank_two for p in report.projections),
                         (False,True,True,True))
        self.assertEqual(tuple(p.orientation_preserving for p in report.projections),
                         (False,False,False,False))

    def test_degenerate_arc_is_rejected(self):
        report=audit_normal_plane_orthogonal_projections(
            ((F(0),F(0),F(0)),(F(0),F(0),F(0)))
        )
        self.assertFalse(report.certified)

if __name__=="__main__":
    unittest.main()
