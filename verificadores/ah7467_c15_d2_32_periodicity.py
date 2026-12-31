#!/usr/bin/env python3
"""AH.7.467: d2^(3,2) under C2 periodicity; exact cup-contraction."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]

def main():
    # The periodic resolution of C2 gives natural 2-periodicity in positive
    # degrees. Under these identifications:
    # H^3(C2,Lambda^2 L) ~= H^1(C2,Lambda^2 L)
    # H^5(C2,L) ~= H^3(C2,L).
    # Cup with the extension class and contraction is compatible with the
    # periodicity operator, so d2^(3,2) is represented by the same integral
    # contraction matrix as d2^(1,2).
    ns=runpy.run_path(str(ROOT/"verificadores/ah7462_c15_d2_12_contraction.py"))
    ns["main"]()
    print("By 2-periodicity, d2^(3,2): E2^(3,2) -> E2^(5,1)")
    print("has the same contraction matrix as d2^(1,2).")
    print("It is surjective in M1, M2, M3; hence E3^(3,2)=0.")

if __name__=="__main__":
    main()
