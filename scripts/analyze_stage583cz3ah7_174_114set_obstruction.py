#!/usr/bin/env python3
"""AH.7.174: exact comparison of the 114-set and 113-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(114,m)-deficit(113,m)

def universal_bound(m:int)->int:
    if m<339:
        raise ValueError("the improved 114-set bound is asserted only for m>=339")
    return max((1<<m)-deficit(114,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(336,340)}
    assert all(values[str(m)]<0 for m in (336,337,338))
    assert values["339"]>0
    # Normalize by C(m,113): C(m,114)/C(m,113)=(m-113)/114.
    # For r<113, C(m,r)/C(m,113) decreases with m.
    for m in range(339,351):
        assert delta(m+1)*C(m,113)>delta(m)*C(m+1,113)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.174",
      "formula":"D114-D113=C(m,114)-C(m,113)-sum_{r=2}^{112}C(m,r)",
      "delta_336_to_339":values,
      "first_positive_threshold":339,
      "monotonicity":"After division by C(m,113), (m-113)/114 increases and every lower-binomial ratio C(m,r)/C(m,113), r<113, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D114,3*2^(m-2)) for m>=339, conditional on the inherited structural and singleton lemmas.",
      "bound_at_339":universal_bound(339),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":339,"deltas":values,"bound_at_339":result["bound_at_339"]}))
if __name__=="__main__": main()
