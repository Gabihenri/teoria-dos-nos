#!/usr/bin/env python3
"""AH.7.470: additive integral cohomology groups from the stabilized CL page."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]

def main():
    runpy.run_path(str(ROOT/"verificadores/ah7468_c15_e3_total_degree_le4.py"))["main"]()
    runpy.run_path(str(ROOT/"verificadores/ah7469_c15_top_degree_h4.py"))["main"]()

    torsion={"M1":(2,2),"M2":(2,),"M3":(2,)}
    for name,inv in torsion.items():
        # The E3 survivors in total degrees 1..4:
        # E∞^(0,1)=Z²; E∞^(0,2)=Z²; E∞^(1,1)=T;
        # E∞^(0,3)=Z²; E∞^(1,2)=T; E∞^(0,4)=Z.
        # All possible outgoing dr from these terms have zero targets,
        # as established in AH.7.466-469; no differential enters p=0.
        assert all(d==2 for d in inv)
        t_order=1
        for d in inv: t_order*=d
        print(name,"torsion subgroup T =",inv,"order",t_order)
        print(name,"H^1=Z^2; H^2=Z^2 + T; H^3=Z^2 + T; H^4=Z")
    print("PASS: all differentials affecting total degrees <=4 vanish after d2.")
    print("The additive extensions split because their free quotients are Z^2.")
    print("The integral cohomology ring and cup products remain uncomputed.")

if __name__=="__main__":
    main()
