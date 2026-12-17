#!/usr/bin/env python3
"""AH.7.194: exact comparison of the 134-set and 133-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(134,m)-deficit(133,m)

def universal_bound(m:int)->int:
    if m<399:
        raise ValueError("the improved 134-set bound is asserted only for m>=399")
    return max((1<<m)-deficit(134,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(396,400)}
    assert all(values[str(m)]<0 for m in (396,397,398))
    assert values["399"]>0
    for m in range(399,412):
        assert delta(m+1)*C(m,133)>delta(m)*C(m+1,133)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.194",
      "formula":"D134-D133=C(m,134)-C(m,133)-sum_{r=2}^{131}C(m,r)",
      "delta_396_to_399":values,
      "first_positive_threshold":399,
      "monotonicity":"After division by C(m,133), (m-133)/134 increases and every lower-binomial ratio C(m,r)/C(m,133), r<133, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D134,3*2^(m-2)) for m>=399, conditional on inherited structural and singleton lemmas.",
      "bound_at_399":universal_bound(399),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":399,"deltas":values,"bound_at_399":result["bound_at_399"]}))
if __name__=="__main__": main()
