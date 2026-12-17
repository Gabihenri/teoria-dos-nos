#!/usr/bin/env python3
"""AH.7.182: exact comparison of the 122-set and 121-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(122,m)-deficit(121,m)

def universal_bound(m:int)->int:
    if m<363:
        raise ValueError("the improved 122-set bound is asserted only for m>=363")
    return max((1<<m)-deficit(122,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(360,364)}
    assert all(values[str(m)]<0 for m in (360,361,362))
    assert values["363"]>0
    # Normalize by C(m,121): C(m,122)/C(m,121)=(m-121)/122.
    # For r<121, C(m,r)/C(m,121) decreases with m.
    for m in range(363,376):
        assert delta(m+1)*C(m,121)>delta(m)*C(m+1,121)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.182",
      "formula":"D122-D121=C(m,122)-C(m,121)-sum_{r=2}^{119}C(m,r)",
      "delta_360_to_363":values,
      "first_positive_threshold":363,
      "monotonicity":"After division by C(m,121), (m-121)/122 increases and every lower-binomial ratio C(m,r)/C(m,121), r<121, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D122,3*2^(m-2)) for m>=363, conditional on the inherited structural and singleton lemmas.",
      "bound_at_363":universal_bound(363),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":363,"deltas":values,"bound_at_363":result["bound_at_363"]}))
if __name__=="__main__": main()
