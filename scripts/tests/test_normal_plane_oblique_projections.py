import unittest
from fractions import Fraction as F
from scripts.audit_normal_plane_oblique_projections import audit_normal_plane_oblique_projections

class TestNormalPlaneObliqueProjections(unittest.TestCase):
    def vertices(self):
        return (
            (F(-1,2),F(3,2),F(0)),
            (F(0),F(2),F(1)),
            (F(2),F(0),F(1)),
            (F(0),F(0),F(0)),
            (F(2),F(2),F(-1)),
            (F(5,2),F(1),F(2)),
        )

    def directions(self):
        return (
            (F(1),F(0),F(0)),
            (F(0),F(1),F(1)),
            (F(0),F(0),F(1)),
            (F(1),F(0),F(0)),
        )

    def test_four_oblique_maps_are_orientation_preserving_isomorphisms(self):
        report=audit_normal_plane_oblique_projections(self.vertices(),self.directions())
        self.assertTrue(report.certified,report.errors)
        self.assertEqual(tuple(p.determinant for p in report.projections),
                         (F(1,12),F(5,2),F(9,10),F(1312,45)))
        self.assertTrue(all(p.rank_two and p.orientation_preserving for p in report.projections))

    def test_direction_in_source_normal_plane_is_rejected(self):
        directions=list(self.directions())
        directions[0]=(F(0),F(1),F(-1))
        report=audit_normal_plane_oblique_projections(self.vertices(),tuple(directions))
        self.assertFalse(report.certified)

    def test_direction_parallel_to_target_plane_is_rejected(self):
        directions=list(self.directions())
        directions[0]=(F(0),F(1),F(-1,2))
        report=audit_normal_plane_oblique_projections(self.vertices(),tuple(directions))
        self.assertFalse(report.certified)

    def test_missing_direction_is_rejected(self):
        report=audit_normal_plane_oblique_projections(self.vertices(),self.directions()[:-1])
        self.assertFalse(report.certified)

if __name__=="__main__":
    unittest.main()
