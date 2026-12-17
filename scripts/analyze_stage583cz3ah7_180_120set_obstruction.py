#!/usr/bin/env python3
"""AH.7.180: exact comparison of the 120-set and 119-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(120,m)-deficit(119,m)

def universal_bound(m:int)->int:
    if m<357:
        raise ValueError("the improved 120-set bound is asserted only for m>=357")
    return max((1<<m)-deficit(120,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(354,358)}
    assert all(values[str(m)]<0 for m in (354,355,356))
    assert values["357"]>0
    # Normalize by C(m,119): C(m,120)/C(m,119)=(m-119)/120.
    # For r<119, C(m,r)/C(m,119) decreases with m.
    for m in range(357,370):
        assert delta(m+1)*C(m,119)>delta(m)*C(m+1,119)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.180",
      "formula":"D120-D119=C(m,120)-C(m,119)-sum_{r=2}^{117}C(m,r)",
      "delta_354_to_357":values,
      "first_positive_threshold":357,
      "monotonicity":"After division by C(m,119), (m-119)/120 increases and every lower-binomial ratio C(m,r)/C(m,119), r<119, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D120,3*2^(m-2)) for m>=357, conditional on the inherited structural and singleton lemmas.",
      "bound_at_357":universal_bound(357),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":357,"deltas":values,"bound_at_357":result["bound_at_357"]}))
if __name__=="__main__": main()
