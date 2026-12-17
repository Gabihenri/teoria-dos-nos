#!/usr/bin/env python3
"""AH.7.166: exact comparison of the 106-set and 105-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(106,m)-deficit(105,m)

def universal_bound(m:int)->int:
    if m<315:
        raise ValueError("the improved 106-set bound is asserted only for m>=315")
    return max((1<<m)-deficit(106,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(312,316)}
    assert all(values[str(m)]<0 for m in (312,313,314))
    assert values["315"]>0
    # Normalize by C(m,105): C(m,106)/C(m,105)=(m-105)/106
    # increases, while every lower ratio C(m,r)/C(m,105), r<105, decreases.
    for m in range(315,325):
        assert delta(m+1)*C(m,105)>delta(m)*C(m+1,105)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.166",
      "formula":"D106-D105=C(m,106)-C(m,105)-sum_{r=2}^{104}C(m,r)",
      "delta_312_to_315":values,
      "first_positive_threshold":315,
      "monotonicity":"After division by C(m,105), (m-105)/106 increases and every lower-binomial ratio C(m,r)/C(m,105), r<105, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D106,3*2^(m-2)) for m>=315, conditional on the inherited structural and singleton lemmas.",
      "bound_at_315":universal_bound(315),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":315,"deltas":values,"bound_at_315":result["bound_at_315"]}))
if __name__=="__main__": main()
