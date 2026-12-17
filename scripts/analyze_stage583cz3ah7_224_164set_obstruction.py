#!/usr/bin/env python3
"""AH.7.224: exact comparison of the 164-set and 163-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(164,m)-deficit(163,m)

def universal_bound(m:int)->int:
    if m<489:
        raise ValueError("the improved 164-set bound is asserted only for m>=489")
    return max((1<<m)-deficit(164,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(486,493)}
    assert all(values[str(m)]<0 for m in (486,487,488))
    assert values["489"]>0
    for m in range(489,502):
        assert delta(m+1)*C(m,163)>delta(m)*C(m+1,163)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.224",
      "formula":"D164-D163=C(m,164)-C(m,163)-sum_{r=2}^{162}C(m,r)",
      "delta_486_to_492":values,
      "first_positive_threshold":489,
      "monotonicity":"After division by C(m,163), (m-163)/164 increases and every lower-binomial ratio C(m,r)/C(m,163), r<163, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D164,3*2^(m-2)) for m>=489, conditional on inherited structural and singleton lemmas.",
      "bound_at_489":universal_bound(489),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":489,"deltas":values,"bound_at_489":result["bound_at_489"]}))
if __name__=="__main__": main()
