import unittest
from fractions import Fraction as F
from scripts.verify_spatial_polygonal_embedding import SpatialPolygonalLink
from scripts.verify_spatial_elementary_shear_isotopy import (
    ElementaryShearCertificate, audit_elementary_shear_isotopy,
    elementary_shear_endpoint, composed_shear_point,
)

class TestElementaryShearIsotopy(unittest.TestCase):
    def valid_link(self):
        return SpatialPolygonalLink(
            (((F(0),F(0),F(0)),(F(1),F(0),F(0))),
             ((F(0),F(1),F(1)),(F(0),F(2),F(1)))),
            (False,False),
        )

    def test_composition_certifies_ambient_isotopy(self):
        cert = ElementaryShearCertificate(self.valid_link(),F(2),F(3),F(-1))
        report = audit_elementary_shear_isotopy(cert)
        self.assertTrue(report.certified_ambient_isotopy, report.errors)
        self.assertEqual(report.determinant,F(1))
        self.assertEqual(elementary_shear_endpoint(cert).components[1][0],(F(1),F(4),F(1)))

    def test_x_axis_is_fixed_for_all_parameters(self):
        p=(F(5),F(0),F(0))
        for t in (F(0),F(1,4),F(1,2),F(1)):
            self.assertEqual(composed_shear_point(p,t,F(7),F(-3),F(9)),p)

    def test_composition_order_is_explicit(self):
        p=(F(0),F(1),F(2))
        self.assertEqual(composed_shear_point(p,F(1),F(2),F(3),F(5)),(F(14),F(7),F(2)))

    def test_inconclusive_initial_embedding_rejected(self):
        link=SpatialPolygonalLink(
            (((F(0),F(0),F(0)),(F(1),F(0),F(0))),
             ((F(0),F(1),F(0)),(F(1),F(1),F(0)))),
            (False,False))
        report=audit_elementary_shear_isotopy(ElementaryShearCertificate(link,F(1),F(1),F(1)))
        self.assertFalse(report.certified_ambient_isotopy)

if __name__ == "__main__":
    unittest.main()
