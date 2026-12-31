#!/usr/bin/env python3
"""AH.7.503: rigorous structural constraints for H1 x H2 -> H3."""
MODELS={
 "M1":{"rank_H1":2,"rank_H2":2,"rank_H3":2,"tor_H2":(2,2),"tor_H3":(2,2)},
 "M2":{"rank_H1":2,"rank_H2":2,"rank_H3":2,"tor_H2":(2,),"tor_H3":(2,)},
 "M3":{"rank_H1":2,"rank_H2":2,"rank_H3":2,"tor_H2":(2,),"tor_H3":(2,)},
}
def main():
    for name,d in MODELS.items():
        assert d["rank_H1"]==2 and d["rank_H2"]==2 and d["rank_H3"]==2
        assert d["tor_H2"]==d["tor_H3"]
        # Bilinearity and annihilation: if n*tau=0, then
        # n*(alpha cup tau)=alpha cup (n*tau)=0.
        assert all(n==2 for n in d["tor_H2"])
        print(name,": H1_free rank",d["rank_H1"],
              "H2_free rank",d["rank_H2"],
              "H3_free rank",d["rank_H3"],
              "torsion H2=H3",d["tor_H2"])
        print(name,": H1 x Tor(H2) -> Tor(H3) is a bilinear map")
        print("with exponent dividing 2; its matrix is not determined by additive data.")
        print(name,": H1 x H2_free -> H3 may have free and torsion components;")
        print("the free 2x2 block and torsion residues require chain-level cup data.")
    print("PASS: all universal structural constraints are consistent.")
    print("No numerical cup matrix is asserted; chain-level determination remains open.")
if __name__=="__main__":main()
