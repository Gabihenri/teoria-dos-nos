#!/usr/bin/env python3
"""AH.7.208: exact comparison of the 148-set and 147-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(148,m)-deficit(147,m)

def universal_bound(m:int)->int:
    if m<441:
        raise ValueError("the improved 148-set bound is asserted only for m>=441")
    return max((1<<m)-deficit(148,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(438,444)}
    assert all(values[str(m)]<0 for m in (438,439,440))
    assert values["441"]>0
    for m in range(441,454):
        assert delta(m+1)*C(m,147)>delta(m)*C(m+1,147)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.208",
      "formula":"D148-D147=C(m,148)-C(m,147)-sum_{r=2}^{145}C(m,r)",
      "delta_438_to_443":values,
      "first_positive_threshold":441,
      "monotonicity":"After division by C(m,147), (m-147)/148 increases and every lower-binomial ratio C(m,r)/C(m,147), r<147, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D148,3*2^(m-2)) for m>=441, conditional on inherited structural and singleton lemmas.",
      "bound_at_441":universal_bound(441),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":441,"deltas":values,"bound_at_441":result["bound_at_441"]}))
if __name__=="__main__": main()
