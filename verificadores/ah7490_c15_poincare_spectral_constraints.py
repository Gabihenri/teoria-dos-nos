#!/usr/bin/env python3
"""AH.7.490: Poincare-duality constraints on the homological spectral sequence."""
DATA={
 "M1":{"h1_torsion":(2,2),"h2coh_torsion":(2,2),"e3_02_torsion":(2,2),"e2_11":(2,2)},
 "M2":{"h1_torsion":(2,),"h2coh_torsion":(2,),"e3_02_torsion":(2,),"e2_11":(2,)},
 "M3":{"h1_torsion":(2,),"h2coh_torsion":(2,),"e3_02_torsion":(2,),"e2_11":(2,)},
}
def order_factors(xs):
    out=1
    for x in xs:out*=x
    return out
def main():
    for name,d in DATA.items():
        # Integral PD for an oriented closed 4-manifold: H_2 ~= H^2.
        # Universal coefficients: Tor H^2 ~= Tor H_1.
        assert order_factors(d["h1_torsion"])==order_factors(d["h2coh_torsion"])
        assert d["h1_torsion"]==d["h2coh_torsion"]
        # E_infty(0,2) injects into H_2 and is a subgroup of its torsion subgroup
        # on the torsion part. Equal orders force no further torsion contribution
        # from E_infty(1,1), and no nonzero d3 quotient may reduce it.
        assert d["e3_02_torsion"]==d["h2coh_torsion"]
        assert order_factors(d["e3_02_torsion"])==order_factors(d["h2coh_torsion"])
        print(name,"Tor H1 =",d["h1_torsion"])
        print(name,"Tor H2 = Tor H^2 (PD) =",d["h2coh_torsion"])
        print(name,"AH.488 candidate Tor E3_02 =",d["e3_02_torsion"])
        print(name,"remaining torsion order available to E∞_11 =",1)
    print("PASS: Poincare/UCT torsion-order constraints are consistent with AH.488.")
    print("Necessary consequence: E∞_(1,1) must have zero torsion contribution,")
    print("and no later differential may reduce the AH.488 torsion subgroup.")
    print("This is a constraint, not a chain-level computation of d2 or d3.")
if __name__=="__main__":main()
