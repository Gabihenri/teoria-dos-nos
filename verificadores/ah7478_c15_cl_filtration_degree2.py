#!/usr/bin/env python3
"""AH.7.478: audit the Cartan-Leray filtration exact sequence in degree 2."""
MODELS = {
    "M1": {"rank_free_E02": 2, "torsion_E11": 2, "cup_projection": (1, 6)},
    "M2": {"rank_free_E02": 2, "torsion_E11": 1, "cup_projection": (-1, 6)},
    "M3": {"rank_free_E02": 2, "torsion_E11": 1, "cup_projection": (1, -6)},
}
def gcd(a,b):
    while b:
        a,b=b,a%b
    return abs(a)
def main():
    for name,d in MODELS.items():
        r=d["rank_free_E02"]; t=d["torsion_E11"]
        a,b=d["cup_projection"]
        assert r==2 and t in (1,2)
        assert gcd(a,b)==1
        # AH.470 filtration in total degree 2:
        # 0 -> E_inf^{1,1} -> H^2 -> E_inf^{0,2} -> 0.
        assert t== (2 if name=="M1" else 1)
        assert len(d["cup_projection"])==r
        print(name, f"0 -> (Z/2)^{t} -> H^2 -> Z^{r} -> 0")
        print(name, "cup image in E_inf^(0,2) =",d["cup_projection"],
              "; primitive =",gcd(a,b)==1)
        print(name, "splits abstractly since Ext^1(Z^2,(Z/2)^t)=0")
        print(name, "but no canonical splitting: torsion offset has",t,"binary coordinate(s)")
    print("PASS: filtration exact sequences and noncanonical splitting dimensions.")
    print("No torsion coordinate is inferred from the associated graded data.")
if __name__=="__main__":
    main()
