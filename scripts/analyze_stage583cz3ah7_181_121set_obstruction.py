#!/usr/bin/env python3
"""AH.7.181: exact comparison of the 121-set and 120-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(121,m)-deficit(120,m)

def universal_bound(m:int)->int:
    if m<360:
        raise ValueError("the improved 121-set bound is asserted only for m>=360")
    return max((1<<m)-deficit(121,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(357,361)}
    assert all(values[str(m)]<0 for m in (357,358,359))
    assert values["360"]>0
    # Normalize by C(m,120): C(m,121)/C(m,120)=(m-120)/121.
    # For r<120, C(m,r)/C(m,120) decreases with m.
    for m in range(360,373):
        assert delta(m+1)*C(m,120)>delta(m)*C(m+1,120)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.181",
      "formula":"D121-D120=C(m,121)-C(m,120)-sum_{r=2}^{118}C(m,r)",
      "delta_357_to_360":values,
      "first_positive_threshold":360,
      "monotonicity":"After division by C(m,120), (m-120)/121 increases and every lower-binomial ratio C(m,r)/C(m,120), r<120, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D121,3*2^(m-2)) for m>=360, conditional on the inherited structural and singleton lemmas.",
      "bound_at_360":universal_bound(360),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":360,"deltas":values,"bound_at_360":result["bound_at_360"]}))
if __name__=="__main__": main()
