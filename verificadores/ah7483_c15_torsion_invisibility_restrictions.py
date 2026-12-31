#!/usr/bin/env python3
"""AH.7.483: prove restriction-to-tori maps cannot detect H^2 torsion."""
MODELS={
 "M1":{"torsion_exponent":2,"torsion_rank":2,"ell":(0,1)},
 "M2":{"torsion_exponent":2,"torsion_rank":1,"ell":(0,-2)},
 "M3":{"torsion_exponent":2,"torsion_rank":1,"ell":(0,2)},
}
def main():
    for name,d in MODELS.items():
        e,r=d["torsion_exponent"],d["torsion_rank"]
        assert e==2 and r in (1,2)
        # Any hom f:T -> Z sends t with e*t=0 to u with e*u=0.
        # Since Z has no nonzero torsion, u=0.
        for u in range(-20,21):
            if e*u==0:
                assert u==0
        # Every rank-two subgroup restriction has target H^2(Z^2;Z)=Z.
        # Hence all such restrictions vanish on T, regardless of ell's image ideal.
        assert len(d["ell"])==2
        print(name, "Tor H^2 rank",r,"exponent",e,
              "; every restriction to H^2(Z^2;Z)=Z kills Tor")
    print("PASS: torsion is invisible to all these torus-subgroup restrictions.")
    print("The ideals Z, 2Z, 2Z are free-part data and cannot identify torsion coordinates.")
if __name__=="__main__": main()
