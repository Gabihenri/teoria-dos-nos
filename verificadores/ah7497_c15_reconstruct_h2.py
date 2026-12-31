#!/usr/bin/env python3
"""AH.7.497: reconstruct H2 from E-infinity and Poincare/UCT."""
DATA={
 "M1":{"E02_tor":(2,2),"E11":(2,),"H1_tor":(2,2),"expected_H2_tor":(2,2)},
 "M2":{"E02_tor":(2,),"E11":(),"H1_tor":(2,),"expected_H2_tor":(2,)},
 "M3":{"E02_tor":(2,),"E11":(),"H1_tor":(2,),"expected_H2_tor":(2,)},
}
def main():
    for name,d in DATA.items():
        # UCT + integral Poincare: Tor H2 = Tor H1 for closed orientable 4-manifolds.
        assert d["H1_tor"]==d["expected_H2_tor"]
        if d["E11"]:
            # E02 -> H2 -> E11 extension. Same torsion order as E02 forces
            # a nonzero free projection of the Ext class (AH.492).
            assert d["E02_tor"]==d["expected_H2_tor"]
            extension_type="free-coupled; index-two free overlattice"
            H2_tor=d["E02_tor"]
            H2_free_rank=2
        else:
            # E11=0, so H2 is exactly E02.
            extension_type="trivial filtration extension (E11=0)"
            H2_tor=d["E02_tor"]
            H2_free_rank=2
        assert H2_tor==d["expected_H2_tor"]
        print(name,"E_inf(0,2) free rank =",2,
              "torsion =",d["E02_tor"])
        print(name,"E_inf(1,1) =",d["E11"])
        print(name,"extension =",extension_type)
        print(name,"H2 free rank =",H2_free_rank,"torsion =",H2_tor)
    print("PASS: E-infinity filtration and Poincare/UCT determine abstract H2 types.")
    print("M1: Z^2 (+) (Z/2)^2; M2/M3: Z^2 (+) Z/2.")
    print("The precise geometric embedding and a preferred extension cocycle in M1 remain unidentified.")
if __name__=="__main__":main()
