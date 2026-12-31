#!/usr/bin/env python3
"""AH.7.490: compare Poincare/UCT torsion with the E3_(0,2) candidate."""
DATA={
 "M1":{"h1_torsion":(2,2),"h2coh_torsion":(2,2),"e3_02_torsion":(2,2)},
 "M2":{"h1_torsion":(2,),"h2coh_torsion":(2,),"e3_02_torsion":(2,)},
 "M3":{"h1_torsion":(2,),"h2coh_torsion":(2,),"e3_02_torsion":(2,)},
}
def order(xs):
    out=1
    for x in xs:out*=x
    return out
def main():
    for name,d in DATA.items():
        # UCT gives Tor H^2 ~= Tor H1; integral PD gives H2 ~= H^2.
        assert d["h1_torsion"]==d["h2coh_torsion"]
        assert d["e3_02_torsion"]==d["h2coh_torsion"]
        print(name,"PD/UCT required Tor H2 =",d["h2coh_torsion"],
              "(order",order(d["h2coh_torsion"]),")")
        print(name,"candidate Tor E3_(0,2) =",d["e3_02_torsion"])
        print(name,"comparison agrees at E3 page; no conclusion about E-infinity or extensions.")
    print("PASS: recorded torsion types agree numerically.")
    print("Caution: E-infinity_(0,2) is a filtered subgroup of H2;")
    print("a later differential may reduce its torsion, while E-infinity_(1,1)")
    print("may be absorbed into the free lattice by a nontrivial extension.")
    print("Poincare/UCT alone do not determine d2, d3, or the final extension.")
if __name__=="__main__":main()
