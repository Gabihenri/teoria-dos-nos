import unittest
from fractions import Fraction as F
from scripts.audit_global_normal_plane_transport import audit_global_normal_plane_transport

class TestGlobalNormalPlaneTransport(unittest.TestCase):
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

    def test_composite_transport_is_exact_and_orientation_preserving(self):
        report=audit_global_normal_plane_transport(self.vertices(),self.directions())
        self.assertTrue(report.certified,report.errors)
        self.assertEqual(report.composite_matrix,
                         ((F(-82,15),F(0)),(F(-16,5),F(-1))))
        self.assertEqual(report.composite_determinant,F(82,15))
        self.assertEqual(report.composite_determinant,
                         F(1,12)*F(5,2)*F(9,10)*F(1312,45))

    def test_invalid_local_direction_blocks_global_transport(self):
        directions=list(self.directions())
        directions[0]=(F(1),F(-1),F(0))
        report=audit_global_normal_plane_transport(self.vertices(),tuple(directions))
        self.assertFalse(report.certified)
        self.assertIsNone(report.composite_matrix)

if __name__=="__main__":
    unittest.main()
