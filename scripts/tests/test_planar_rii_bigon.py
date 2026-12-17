import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_planar_rii_bigon import Crossing, BigonCertificate, validate_bigon

def cert(sign_b=-1, over_b="u", connect=True):
    a=Crossing("A",("a0","a1","a2","a3"),("u","v","u","v"),"u",1)
    # B cyclic order is b1,b0,b2,b3; labels follow that order.
    b=Crossing("B",("b1","b0","b2","b3"),("v","u","v","u"),over_b,sign_b)
    edges=(("a0","b0"),("a1","b1"),("a2","x"),("a3","y"),("b2","z"),("b3","w"))
    if not connect:
        edges=(("a0","x"),("a1","b1"),("a2","b0"),("a3","y"),("b2","z"),("b3","w"))
    rotation=(("A",a.cyclic_darts),("B",b.cyclic_darts),
              ("X",("x",)),("Y",("y",)),("Z",("z",)),("W",("w",)))
    return BigonCertificate(edges,(a,b),rotation)

class TestPlanarRIIBigon(unittest.TestCase):
    def test_accepts_supplied_bigondisk(self):
        self.assertEqual(validate_bigon(cert()), [])
    def test_rejects_equal_crossing_signs(self):
        self.assertTrue(any("signs" in e for e in validate_bigon(cert(sign_b=1))))
    def test_rejects_different_overstrand(self):
        self.assertTrue(any("same strand" in e for e in validate_bigon(cert(over_b="v"))))
    def test_rejects_missing_two_edge_bigondisk(self):
        self.assertTrue(validate_bigon(cert(connect=False)))
    def test_rejects_bad_crossing_sign(self):
        c=cert()
        bad=Crossing("A",c.crossings[0].cyclic_darts,c.crossings[0].strand_by_dart,"u",0)
        self.assertTrue(any("sign" in e for e in validate_bigon(
            BigonCertificate(c.edge_pairs,(bad,c.crossings[1]),c.rotation))))

    def test_rejects_unrelated_two_edge_face(self):
        c=cert()
        # Keep two A--B edges, but separate their darts in B's rotation.
        # Add a different C--D bigon elsewhere: it must not certify A--B.
        edges=c.edge_pairs+(
            ("c0","d0"),("c1","d1"),("c2","r"),("c3","s"),
            ("d2","t"),("d3","u"),
        )
        rotation=(
            ("A",("a0","a1","a2","a3")),
            ("B",("b0","b1","b3","b2")),
            ("C",("c0","c1","c2","c3")),
            ("D",("d1","d0","d2","d3")),
            ("X",("x",)),("Y",("y",)),("Z",("z",)),("W",("w",)),
            ("R",("r",)),("S",("s",)),("T",("t",)),("U",("u",)),
        )
        b_unrelated=Crossing("B",("b0","b1","b3","b2"),("u","v","u","v"),"u",-1)
        crossings=(c.crossings[0],b_unrelated)
        self.assertTrue(any(
            "for the candidate crossings" in e
            for e in validate_bigon(BigonCertificate(edges,crossings,rotation))
        ))


    def test_rejects_duplicate_dart_in_rotation(self):
        c=cert()
        rotation=c.rotation+(("X_extra",("a0",)),)
        self.assertTrue(any(
            "occurs more than once" in e
            for e in validate_bigon(BigonCertificate(c.edge_pairs,c.crossings,rotation))
        ))

    def test_rejects_nonplanar_disconnected_component(self):
        c=cert()
        k33_rotation=(
            ("U0",("u00","u01","u02")),
            ("U1",("u10","u11","u12")),
            ("U2",("u20","u21","u22")),
            ("V0",("v00","v01","v02")),
            ("V1",("v10","v11","v12")),
            ("V2",("v20","v21","v22")),
        )
        k33_edges=(
            ("u00","v00"),("u01","v10"),("u02","v20"),
            ("u10","v01"),("u11","v11"),("u12","v21"),
            ("u20","v02"),("u21","v12"),("u22","v22"),
        )
        self.assertTrue(any(
            "not a planar sphere embedding" in e
            for e in validate_bigon(BigonCertificate(
                c.edge_pairs+k33_edges,c.crossings,c.rotation+k33_rotation
            ))
        ))

    def test_rejects_duplicate_edge_dart(self):
        c=cert()
        edges=c.edge_pairs+(("a0","q"),)
        self.assertTrue(any("more than one" in e for e in validate_bigon(
            BigonCertificate(edges,c.crossings,c.rotation))))

if __name__=="__main__": unittest.main()
