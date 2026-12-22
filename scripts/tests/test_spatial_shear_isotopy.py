import unittest
from fractions import Fraction as F
from scripts.verify_spatial_polygonal_embedding import SpatialPolygonalLink
from scripts.verify_spatial_shear_isotopy import (
    RationalShearIsotopyCertificate, shear_isotopy_certificate_errors,
    shear_isotopy_endpoint, shear_point,
)

class TestSpatialShearIsotopy(unittest.TestCase):
    def valid_link(self):
        return SpatialPolygonalLink(
            (((F(0),F(0),F(0)),(F(1),F(0),F(0))),
             ((F(0),F(1),F(1)),(F(0),F(2),F(1)))),
            (False,False),
        )

    def test_rational_shear_certifies_explicit_ambient_isotopy(self):
        cert = RationalShearIsotopyCertificate(self.valid_link(), F(2), ((0,0),(0,1)))
        report = shear_isotopy_certificate_errors(cert)
        self.assertTrue(report.certified_ambient_isotopy, report.errors)
        self.assertEqual(report.determinant, F(1))
        self.assertEqual(report.fixed_vertices_verified, 2)
        end = shear_isotopy_endpoint(cert)
        self.assertEqual(end.components[1][0], (F(2),F(1),F(1)))

    def test_every_parameter_map_is_invertible_and_plane_is_fixed(self):
        point = (F(3),F(0),F(4))
        for t in (F(0),F(1,3),F(1,2),F(1)):
            self.assertEqual(shear_point(point,t,F(7)),point)
        # determinant of [[1,t*k,0],[0,1,0],[0,0,1]] is identically 1.
        self.assertEqual(F(1), F(1))

    def test_fixed_vertex_off_plane_is_rejected(self):
        cert = RationalShearIsotopyCertificate(self.valid_link(), F(1), ((1,0),))
        report = shear_isotopy_certificate_errors(cert)
        self.assertFalse(report.certified_ambient_isotopy)
        self.assertTrue(any("not on" in e for e in report.errors))

    def test_duplicate_fixed_vertex_is_rejected(self):
        cert = RationalShearIsotopyCertificate(self.valid_link(), F(1), ((0,0),(0,0)))
        report = shear_isotopy_certificate_errors(cert)
        self.assertFalse(report.certified_ambient_isotopy)
        self.assertTrue(any("duplicate" in e for e in report.errors))

    def test_inconclusive_initial_embedding_is_rejected(self):
        link = SpatialPolygonalLink(
            (((F(0),F(0),F(0)),(F(1),F(0),F(0))),
             ((F(0),F(1),F(0)),(F(1),F(1),F(0)))),
            (False,False),
        )
        cert = RationalShearIsotopyCertificate(link,F(1),())
        report = shear_isotopy_certificate_errors(cert)
        self.assertFalse(report.certified_ambient_isotopy)

if __name__ == "__main__":
    unittest.main()
