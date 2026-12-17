#!/usr/bin/env python3
"""AH.7.192: exact comparison of the 132-set and 131-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(132,m)-deficit(131,m)

def universal_bound(m:int)->int:
    if m<393:
        raise ValueError("the improved 132-set bound is asserted only for m>=393")
    return max((1<<m)-deficit(132,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(390,394)}
    assert all(values[str(m)]<0 for m in (390,391,392))
    assert values["393"]>0
    # Normalize by C(m,131): C(m,132)/C(m,131)=(m-131)/132.
    # For r<131, C(m,r)/C(m,131) decreases with m.
    for m in range(393,406):
        assert delta(m+1)*C(m,131)>delta(m)*C(m+1,131)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.192",
      "formula":"D132-D131=C(m,132)-C(m,131)-sum_{r=2}^{129}C(m,r)",
      "delta_390_to_393":values,
      "first_positive_threshold":393,
      "monotonicity":"After division by C(m,131), (m-131)/132 increases and every lower-binomial ratio C(m,r)/C(m,131), r<131, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D132,3*2^(m-2)) for m>=393, conditional on the inherited structural and singleton lemmas.",
      "bound_at_393":universal_bound(393),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":393,"deltas":values,"bound_at_393":result["bound_at_393"]}))
if __name__=="__main__": main()
