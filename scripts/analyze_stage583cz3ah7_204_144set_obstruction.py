#!/usr/bin/env python3
"""AH.7.204: exact comparison of the 144-set and 143-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(144,m)-deficit(143,m)

def universal_bound(m:int)->int:
    if m<429:
        raise ValueError("the improved 144-set bound is asserted only for m>=429")
    return max((1<<m)-deficit(144,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(426,432)}
    assert all(values[str(m)]<0 for m in (426,427,428))
    assert values["429"]>0
    for m in range(429,442):
        assert delta(m+1)*C(m,143)>delta(m)*C(m+1,143)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.204",
      "formula":"D144-D143=C(m,144)-C(m,143)-sum_{r=2}^{141}C(m,r)",
      "delta_426_to_431":values,
      "first_positive_threshold":429,
      "monotonicity":"After division by C(m,143), (m-143)/144 increases and every lower-binomial ratio C(m,r)/C(m,143), r<143, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D144,3*2^(m-2)) for m>=429, conditional on inherited structural and singleton lemmas.",
      "bound_at_429":universal_bound(429),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":429,"deltas":values,"bound_at_429":result["bound_at_429"]}))
if __name__=="__main__": main()
