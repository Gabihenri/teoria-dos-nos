#!/usr/bin/env python3
"""AH.7.217: exact comparison of the 157-set and 156-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(157,m)-deficit(156,m)

def universal_bound(m:int)->int:
    if m<468:
        raise ValueError("the improved 157-set bound is asserted only for m>=468")
    return max((1<<m)-deficit(157,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(465,472)}
    assert all(values[str(m)]<0 for m in (465,466,467))
    assert values["468"]>0
    for m in range(468,481):
        assert delta(m+1)*C(m,156)>delta(m)*C(m+1,156)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.217",
      "formula":"D157-D156=C(m,157)-C(m,156)-sum_{r=2}^{155}C(m,r)",
      "delta_465_to_471":values,
      "first_positive_threshold":468,
      "monotonicity":"After division by C(m,156), (m-156)/157 increases and every lower-binomial ratio C(m,r)/C(m,156), r<156, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D157,3*2^(m-2)) for m>=468, conditional on inherited structural and singleton lemmas.",
      "bound_at_468":universal_bound(468),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":468,"deltas":values,"bound_at_468":result["bound_at_468"]}))
if __name__=="__main__": main()
