import unittest
from fractions import Fraction as F
from scripts.verify_pl_ball_map import PLBallMapCertificate,audit_pl_ball_map

class TestPLBallMap(unittest.TestCase):
    def tetra(self):
        v=((F(0),F(0),F(0)),(F(1),F(0),F(0)),
           (F(0),F(1),F(0)),(F(0),F(0),F(1)))
        return v

    def test_identity_map_fixes_boundary_and_preserves_orientation(self):
        v=self.tetra()
        cert=PLBallMapCertificate(v,v,((0,1,2,3),),((0,1,2,3),),(0,1,2,3),(0,1,2,3))
        report=audit_pl_ball_map(cert)
        self.assertTrue(report.certified_relative_pl_homeomorphism,report.errors)
        self.assertEqual(report.mapped_tetrahedra,1)
        self.assertEqual(report.boundary_vertices_fixed,4)

    def test_boundary_moved_is_rejected(self):
        v=self.tetra()
        cert=PLBallMapCertificate(v,v,((0,1,2,3),),((0,1,2,3),),(1,0,2,3),(0,1,2,3))
        report=audit_pl_ball_map(cert)
        self.assertFalse(report.certified_relative_pl_homeomorphism)
        self.assertTrue(any("not fixed" in e for e in report.errors))

    def test_orientation_reversal_is_rejected(self):
        v=self.tetra()
        cert=PLBallMapCertificate(v,v,((0,1,2,3),),((0,1,2,3),),(0,2,1,3),(0,1,2,3))
        report=audit_pl_ball_map(cert)
        self.assertFalse(report.certified_relative_pl_homeomorphism)
        self.assertTrue(any("orientation" in e for e in report.errors))

    def test_missing_target_tetrahedron_is_rejected(self):
        v=self.tetra()
        cert=PLBallMapCertificate(v,v,((0,1,2,3),),(),(0,1,2,3),(0,1,2,3))
        report=audit_pl_ball_map(cert)
        self.assertFalse(report.certified_relative_pl_homeomorphism)

    def test_nonbijective_vertex_map_is_rejected(self):
        v=self.tetra()
        cert=PLBallMapCertificate(v,v,((0,1,2,3),),((0,1,2,3),),(0,0,2,3),(0,1,2,3))
        report=audit_pl_ball_map(cert)
        self.assertFalse(report.certified_relative_pl_homeomorphism)


    def test_explicit_tetrahedral_ball_subdivision_moves_only_interior_vertex(self):
        boundary=self.tetra()
        source=boundary+((F(1,4),F(1,4),F(1,4)),)
        target=boundary+((F(1,5),F(1,5),F(1,5)),)
        cells=((0,1,2,4),(0,1,3,4),(0,2,3,4),(1,2,3,4))
        cert=PLBallMapCertificate(
            source,target,cells,cells,(0,1,2,3,4),(0,1,2,3),((0,4,1),),((0,4,1),)
        )
        report=audit_pl_ball_map(cert)
        self.assertTrue(report.certified_relative_pl_homeomorphism,report.errors)
        self.assertEqual(report.mapped_tetrahedra,4)
        self.assertEqual(report.boundary_vertices_fixed,4)
        self.assertEqual(report.orientation_checks,4)
        self.assertEqual(report.marked_arcs_checked,1)
        self.assertNotEqual(source[4],target[4])


    def test_marked_arc_not_preserved_is_rejected(self):
        boundary=self.tetra()
        source=boundary+((F(1,4),F(1,4),F(1,4)),)
        target=boundary+((F(1,5),F(1,5),F(1,5)),)
        cells=((0,1,2,4),(0,1,3,4),(0,2,3,4),(1,2,3,4))
        cert=PLBallMapCertificate(
            source,target,cells,cells,(0,1,2,3,4),(0,1,2,3),
            ((0,4,1),),((0,2,4),)
        )
        report=audit_pl_ball_map(cert)
        self.assertFalse(report.certified_relative_pl_homeomorphism)
        self.assertTrue(any("not mapped to its target path" in e for e in report.errors))

if __name__=="__main__":
    unittest.main()
