#!/usr/bin/env python3
"""AH.7.511: reduction of the integral H1 cup product into H2(-; F2)."""
MODELS={
 "M1":{"free_integral":(1,6),"torsion_integral":(0,1),"free_rank":2,"tor_rank":2},
 "M2":{"free_integral":(-1,6),"torsion_integral":(0,),"free_rank":2,"tor_rank":1},
 "M3":{"free_integral":(1,-6),"torsion_integral":(0,),"free_rank":2,"tor_rank":1},
}
def main():
    for name,d in MODELS.items():
        free=tuple(v%2 for v in d["free_integral"])
        tor=tuple(v%2 for v in d["torsion_integral"])
        assert len(free)==d["free_rank"] and len(tor)==d["tor_rank"]
        assert free==(1,0)
        if name=="M1": assert tor==(0,1)
        else: assert tor==(0,)
        # UCT coefficient sequence injects H²(Z)/2 into H²(F2).
        # Thus these coordinates determine rho₂(x₁ cup x₂) in the
        # corresponding reduced-integral subspace; no Tor-lift component
        # outside this image is being asserted.
        print(name,": rho2(x1 cup x2) free coordinates =",free,
              "; reduced integral torsion coordinates =",tor)
        print(name,": product is nonzero in H²(F2) (primitive free coordinate).")
    print("PASS: reduction coordinates are the mod-2 residues of AH.502.")
    print("No full H1(F2) x H1(F2) multiplication table is claimed.")
if __name__=="__main__":main()
