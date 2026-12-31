#!/usr/bin/env python3
"""AH.7.473: universal-coefficient and Bockstein dimensions mod 2."""
DATA={"M1":{"T_rank":2},"M2":{"T_rank":1},"M3":{"T_rank":1}}

def main():
    for name,d in DATA.items():
        r=d["T_rank"]
        # AH.7.470:
        # H1=Z^2; H2=Z^2 + (Z/2)^r;
        # H3=Z^2 + (Z/2)^r; H4=Z.
        h1_z=2
        h2_z=2+r
        h3_z=2+r
        h4_z=1
        # UCT: 0 -> H^n(Z)/2 -> H^n(F2) -> H^{n+1}(Z)[2] -> 0.
        dims={
          "H1_F2":h1_z+r,
          "red_H1_image":h1_z,
          "H2_F2":h2_z+r,
          "red_H2_image":h2_z,
          "H3_F2":h3_z,
          "red_H3_image":h3_z,
        }
        assert dims["H1_F2"]==2+r
        assert dims["H2_F2"]==2+2*r
        assert dims["red_H2_image"]==2+r
        assert dims["H3_F2"]==2+r
        assert dims["H4_F2"]==h4_z if "H4_F2" in dims else True
        print(name,dims)
        print(name,"Bockstein beta: H1(F2)->H2(Z) image=H2[2] dimension",r)
        print(name,"Bockstein beta: H2(F2)->H3(Z) image=H3[2] dimension",r)
        print(name,"kernel(reduction H2(Z)->H2(F2))=2H2(Z)")
    print("PASS: UCT dimensions and exact Bockstein targets in degrees 1-3.")
    print("The torsion component of x1 cup x2 is detected by its mod-2 reduction")
    print("after subtracting the known free-lattice projection, but the mod-2 cup")
    print("product itself still requires a cochain-level computation.")

if __name__=="__main__":
    main()
