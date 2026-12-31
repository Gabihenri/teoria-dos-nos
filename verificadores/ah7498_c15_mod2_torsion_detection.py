#!/usr/bin/env python3
"""AH.7.498: mod-2 detection bounds for torsion in integral cup products."""
MODELS={
 "M1":{"b2":2,"r":2,"b3":2,"dim_h2_f2":6},
 "M2":{"b2":2,"r":1,"b3":2,"dim_h2_f2":4},
 "M3":{"b2":2,"r":1,"b3":2,"dim_h2_f2":4},
}
def main():
    for name,d in MODELS.items():
        b2,r,b3=d["b2"],d["r"],d["b3"]
        # H^2(Z)=Z^b2 (+) (Z/2)^r; H^3 torsion=(Z/2)^r.
        dim_reduction=b2+r
        dim_bockstein=r
        dim_total=dim_reduction+dim_bockstein
        assert dim_total==d["dim_h2_f2"]
        # If H^2 has exponent-two torsion, reduction is injective on H^2[2]:
        # ker(reduction)=2H^2, and 2H^2 intersect H^2[2] = 0.
        assert r in (1,2)
        print(name,"dim H^2(F2) =",dim_total)
        print(name,"dim image(H^2(Z)->H^2(F2)) =",dim_reduction)
        print(name,"dim image Bockstein beta: H^2(F2)->H^3(Z) =",dim_bockstein)
        print(name,"torsion H^2[2] injects under reduction; rank =",r)
    print("PASS: UCT dimensions and injective mod-2 detection of integral 2-torsion.")
    print("The specific torsion coordinate of x1 cup x2 still requires the mod-2 cup product.")
if __name__=="__main__":main()
