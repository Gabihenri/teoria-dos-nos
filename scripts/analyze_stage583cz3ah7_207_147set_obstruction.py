#!/usr/bin/env python3
"""AH.7.207: exact comparison of the 147-set and 146-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(147,m)-deficit(146,m)

def universal_bound(m:int)->int:
    if m<438:
        raise ValueError("the improved 147-set bound is asserted only for m>=438")
    return max((1<<m)-deficit(147,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(435,441)}
    assert all(values[str(m)]<0 for m in (435,436,437))
    assert values["438"]>0
    for m in range(438,451):
        assert delta(m+1)*C(m,146)>delta(m)*C(m+1,146)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.207",
      "formula":"D147-D146=C(m,147)-C(m,146)-sum_{r=2}^{144}C(m,r)",
      "delta_435_to_440":values,
      "first_positive_threshold":438,
      "monotonicity":"After division by C(m,146), (m-146)/147 increases and every lower-binomial ratio C(m,r)/C(m,146), r<146, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D147,3*2^(m-2)) for m>=438, conditional on inherited structural and singleton lemmas.",
      "bound_at_438":universal_bound(438),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":438,"deltas":values,"bound_at_438":result["bound_at_438"]}))
if __name__=="__main__": main()
