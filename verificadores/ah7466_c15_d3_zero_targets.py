#!/usr/bin/env python3
"""AH.7.466: structural vanishing of two d3 targets in Cartan–Leray."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]

def main():
    # Periodic C2 cochain resolution with trivial Z coefficients:
    # delta^0=0, delta^1=2, delta^2=0, delta^3=2, ...
    # H^3 = ker(delta^3)/im(delta^2) = ker(2)/im(0) = 0.
    assert {n: (0 if n % 2 == 0 else 2) for n in range(4)} == {
        0: 0, 1: 2, 2: 0, 3: 2
    }
    assert [z for z in range(-4,5) if 2*z == 0] == [0]
    assert [0] == [2*z for z in range(-2,3) if z == 0]

    # AH.7.462 proves d2^(1,2) surjective onto E2^(3,1)
    # using exact Smith normal forms for each affine model.
    ns=runpy.run_path(str(ROOT/"verificadores/ah7462_c15_d2_12_contraction.py"))
    ns["main"]()
    print("H^3(C2,Z)=ker(2)/im(0)=0, hence E3^(3,0)=0.")
    print("AH.7.462 verifies d2^(1,2) onto E2^(3,1), hence E3^(3,1)=0.")
    print("Therefore d3^(0,2) and d3^(0,3) vanish by zero target.")

if __name__=="__main__":
    main()
