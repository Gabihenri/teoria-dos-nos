#!/usr/bin/env python3
"""AH.7.230: exact comparison of the 170-set and 169-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(170,m)-deficit(169,m)

def universal_bound(m:int)->int:
    if m<507:
        raise ValueError("the improved 170-set bound is asserted only for m>=507")
    return max((1<<m)-deficit(170,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(504,511)}
    assert all(values[str(m)]<0 for m in (504,505,506))
    assert values["507"]>0
    for m in range(507,520):
        assert delta(m+1)*C(m,169)>delta(m)*C(m+1,169)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.230",
      "formula":"D170-D169=C(m,170)-C(m,169)-sum_{r=2}^{168}C(m,r)",
      "delta_504_to_510":values,
      "first_positive_threshold":507,
      "monotonicity":"After division by C(m,169), (m-169)/170 increases and every lower-binomial ratio C(m,r)/C(m,169), r<169, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D170,3*2^(m-2)) for m>=507, conditional on inherited structural and singleton lemmas.",
      "bound_at_507":universal_bound(507),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":507,"deltas":values,"bound_at_507":result["bound_at_507"]}))
if __name__=="__main__": main()
