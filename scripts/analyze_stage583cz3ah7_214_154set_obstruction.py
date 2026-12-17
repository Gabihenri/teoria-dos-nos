#!/usr/bin/env python3
"""AH.7.214: exact comparison of the 154-set and 153-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(154,m)-deficit(153,m)

def universal_bound(m:int)->int:
    if m<459:
        raise ValueError("the improved 154-set bound is asserted only for m>=459")
    return max((1<<m)-deficit(154,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(456,463)}
    assert all(values[str(m)]<0 for m in (456,457,458))
    assert values["459"]>0
    for m in range(459,472):
        assert delta(m+1)*C(m,153)>delta(m)*C(m+1,153)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.214",
      "formula":"D154-D153=C(m,154)-C(m,153)-sum_{r=2}^{151}C(m,r)",
      "delta_456_to_462":values,
      "first_positive_threshold":459,
      "monotonicity":"After division by C(m,153), (m-153)/154 increases and every lower-binomial ratio C(m,r)/C(m,153), r<153, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D154,3*2^(m-2)) for m>=459, conditional on inherited structural and singleton lemmas.",
      "bound_at_459":universal_bound(459),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":459,"deltas":values,"bound_at_459":result["bound_at_459"]}))
if __name__=="__main__": main()
