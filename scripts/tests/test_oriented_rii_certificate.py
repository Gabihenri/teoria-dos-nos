import unittest
from scripts.verify_oriented_rii_certificate import RIIpair, ReducedState, validate_comparison

def state(label, sign):
    pair = RIIpair(("c1","c2"),("a","b"),"a",(1,-1),True,True)
    return ReducedState(label,"seed",("u","v"),sign,("p0+","p1-","p2+","p3-"),(pair,))

class OrientedRIICertificateTests(unittest.TestCase):
    def test_accepts_consistent_pair_of_states(self):
        self.assertEqual(validate_comparison(state("Z+",1),state("Z-",-1)), [])

    def test_rejects_nonempty_bigon(self):
        good = state("Z+",1)
        bad_pair = RIIpair(("c1","c2"),("a","b"),"a",(1,-1),False,True)
        bad = ReducedState(good.state,good.residual_crossing,good.residual_strands,good.residual_sign,good.boundary_signature,(bad_pair,))
        self.assertTrue(any("empty bigon" in e for e in validate_comparison(bad,state("Z-",-1))))

    def test_rejects_mismatched_pairing(self):
        plus = state("Z+",1)
        minus = state("Z-",-1)
        changed = RIIpair(("c3","c4"),("a","b"),"a",(1,-1),True,True)
        minus = ReducedState(minus.state,minus.residual_crossing,minus.residual_strands,minus.residual_sign,minus.boundary_signature,(changed,))
        self.assertTrue(any("pairing is not identical" in e for e in validate_comparison(plus,minus)))

    def test_rejects_boundary_mismatch(self):
        plus, minus = state("Z+",1), state("Z-",-1)
        minus = ReducedState(minus.state,minus.residual_crossing,minus.residual_strands,minus.residual_sign,("wrong",),minus.pairs)
        self.assertTrue(any("boundary signatures differ" in e for e in validate_comparison(plus,minus)))


    def test_rejects_equal_residual_signs(self):
        plus, minus = state("Z+",1), state("Z-",-1)
        minus = ReducedState(minus.state,minus.residual_crossing,minus.residual_strands,1,minus.boundary_signature,minus.pairs)
        self.assertTrue(any("residual crossing signs" in e for e in validate_comparison(plus,minus)))

    def test_rejects_different_residual_strands(self):
        plus, minus = state("Z+",1), state("Z-",-1)
        minus = ReducedState(minus.state,minus.residual_crossing,("u","w"),minus.residual_sign,minus.boundary_signature,minus.pairs)
        self.assertTrue(any("residual strand pair differs" in e for e in validate_comparison(plus,minus)))

    def test_rejects_invalid_overstrand(self):
        plus, minus = state("Z+",1), state("Z-",-1)
        bad_pair = RIIpair(("c1","c2"),("a","b"),"c",(1,-1),True,True)
        plus = ReducedState(plus.state,plus.residual_crossing,plus.residual_strands,plus.residual_sign,plus.boundary_signature,(bad_pair,))
        self.assertTrue(any("overstrand" in e for e in validate_comparison(plus,minus)))

if __name__ == "__main__":
    unittest.main()
