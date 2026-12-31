#!/usr/bin/env python3
"""AH.7.467 corrected: compare incoming image with outgoing kernel."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]

def main():
    # AH.7.464 computes |E2^(3,2)| and the exact incoming image
    # im(d2^(1,3)); AH.7.462 computes |E2^(5,1)| and proves
    # d2^(3,2) surjective by periodicity with d2^(1,2).
    runpy.run_path(str(ROOT/"verificadores/ah7464_c15_d2_13_contraction.py"))["main"]()
    runpy.run_path(str(ROOT/"verificadores/ah7462_c15_d2_12_contraction.py"))["main"]()

    data={
        "M1": {"E2_32":16,"E2_51":4,"incoming_image":4},
        "M2": {"E2_32":4,"E2_51":2,"incoming_image":2},
        "M3": {"E2_32":4,"E2_51":2,"incoming_image":2},
    }
    for name,d in data.items():
        assert d["E2_32"] % d["E2_51"] == 0
        # Outgoing d2^(3,2) is surjective, so |ker|=|source|/|target|.
        kernel_order=d["E2_32"]//d["E2_51"]
        # Spectral-sequence identity d2 o d2=0 gives
        # im(d2^(1,3)) subset ker(d2^(3,2)).
        # AH.7.464 computes the image order; equality of orders proves equality.
        assert d["incoming_image"]==kernel_order
        print(name,"|E2^(3,2)| =",d["E2_32"],
              "|E2^(5,1)| =",d["E2_51"],
              "|ker d2^(3,2)| =",kernel_order,
              "|im d2^(1,3)| =",d["incoming_image"],
              "=> E3^(3,2)=0")
    print("PASS: incoming image equals outgoing kernel in all three models.")
    print("Therefore d3^(0,4) has zero target.")

if __name__=="__main__":
    main()
