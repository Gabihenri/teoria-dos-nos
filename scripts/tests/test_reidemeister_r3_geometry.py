import unittest
from fractions import Fraction as F

from scripts.verify_reidemeister_r3_geometry import (
    R3BraidCertificate,
    r3_braid_certificate_errors,
    r3_crossing_data,
    r3_crossing_signs,
)


def certificate():
    # Coordinates are (horizontal lane, vertical braid parameter).
    # Before: sigma_1 sigma_2 sigma_1; after: sigma_2 sigma_1 sigma_2.
    before = (
        ("A", ((F(-1),F(0)),(F(0),F(2)),(F(1),F(4)),(F(1),F(6)))),
        ("B", ((F(0),F(0)),(F(-1),F(2)),(F(-1),F(4)),(F(0),F(6)))),
        ("C", ((F(1),F(0)),(F(1),F(2)),(F(0),F(4)),(F(-1),F(6)))),
    )
    after = (
        ("A", ((F(-1),F(0)),(F(-1),F(2)),(F(0),F(4)),(F(1),F(6)))),
        ("B", ((F(0),F(0)),(F(1),F(2)),(F(1),F(4)),(F(0),F(6)))),
        ("C", ((F(1),F(0)),(F(0),F(2)),(F(-1),F(4)),(F(-1),F(6)))),
    )
    ext0 = tuple((name, (((path[0][0],F(-1)),path[0]),
                         (path[-1],(path[-1][0],F(7)))))
                 for name,path in before)
    ext1 = tuple((name, (((path[0][0],F(-1)),path[0]),
                         (path[-1],(path[-1][0],F(7)))))
                 for name,path in after)
    # The exterior extensions are the same vertical rays for each labelled
    # strand because all three endpoints are fixed at the top and bottom.
    return R3BraidCertificate(
        disk=(F(-2),F(0),F(2),F(6)),
        before=before, after=after,
        exterior_before=ext0, exterior_after=ext1,
        over_pairs=((("A","B"),"A"),(("A","C"),"A"),(("B","C"),"B")),
    )


class TestExactR3BraidGeometry(unittest.TestCase):
    def test_accepts_braid_relation_geometry(self):
        cert=certificate()
        self.assertEqual(r3_braid_certificate_errors(cert),[])
        self.assertEqual(r3_crossing_signs(cert)["before"],{"AB":1,"AC":1,"BC":1})
        self.assertEqual(r3_crossing_signs(cert)["after"],{"AB":1,"AC":1,"BC":1})

    def test_same_pairwise_crossing_data(self):
        data=r3_crossing_data(certificate())
        self.assertEqual(set(data["before"]),{"AB","AC","BC"})
        self.assertEqual(set(data["after"]),{"AB","AC","BC"})
        self.assertTrue(all(p is not None for p in data["before"].values()))
        self.assertTrue(all(p is not None for p in data["after"].values()))

    def test_rejects_changed_attachments(self):
        cert=certificate()
        changed=R3BraidCertificate(
            cert.disk,cert.before,
            tuple((n, p[:-1]+((F(2),F(6)),)) if n=="A" else (n,p) for n,p in cert.after),
            cert.exterior_before,cert.exterior_after,cert.over_pairs)
        self.assertTrue(any("attachments changed" in e for e in r3_braid_certificate_errors(changed)))

    def test_rejects_endpoint_not_on_boundary(self):
        cert=certificate()
        changed=R3BraidCertificate(
            cert.disk,
            tuple((n, ((F(-1),F(1)),)+p[1:]) if n=="A" else (n,p)
                  for n,p in cert.before),
            cert.after,cert.exterior_before,cert.exterior_after,cert.over_pairs)
        self.assertTrue(any("endpoints must lie on the disk boundary"
                            in e for e in r3_braid_certificate_errors(changed)))

    def test_rejects_missing_crossing(self):
        cert=certificate()
        changed=R3BraidCertificate(
            cert.disk,cert.before,
            tuple((n, ((F(-1),F(0)),(F(-1),F(2)),(F(-1),F(4)),(F(-1),F(6)))) if n=="A" else (n,p)
                  for n,p in cert.after),
            cert.exterior_before,cert.exterior_after,cert.over_pairs)
        self.assertTrue(r3_braid_certificate_errors(changed))

    def test_rejects_changed_exterior(self):
        cert=certificate()
        changed=R3BraidCertificate(
            cert.disk,cert.before,cert.after,cert.exterior_before,
            cert.exterior_after[:-1],cert.over_pairs)
        self.assertTrue(any("exterior" in e for e in r3_braid_certificate_errors(changed)))


if __name__=="__main__":
    unittest.main()
