#!/usr/bin/env python3
"""AH.7.168: exact comparison of the 108-set and 107-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(108,m)-deficit(107,m)

def universal_bound(m:int)->int:
    if m<321:
        raise ValueError("the improved 108-set bound is asserted only for m>=321")
    return max((1<<m)-deficit(108,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(318,322)}
    assert all(values[str(m)]<0 for m in (318,319,320))
    assert values["321"]>0
    # Normalize by C(m,107): C(m,108)/C(m,107)=(m-107)/108
    # increases, while every lower ratio C(m,r)/C(m,107), r<107, decreases.
    for m in range(321,331):
        assert delta(m+1)*C(m,107)>delta(m)*C(m+1,107)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.168",
      "formula":"D108-D107=C(m,108)-C(m,107)-sum_{r=2}^{106}C(m,r)",
      "delta_318_to_321":values,
      "first_positive_threshold":321,
      "monotonicity":"After division by C(m,107), (m-107)/108 increases and every lower-binomial ratio C(m,r)/C(m,107), r<107, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D108,3*2^(m-2)) for m>=321, conditional on the inherited structural and singleton lemmas.",
      "bound_at_321":universal_bound(321),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":321,"deltas":values,"bound_at_321":result["bound_at_321"]}))
if __name__=="__main__": main()
