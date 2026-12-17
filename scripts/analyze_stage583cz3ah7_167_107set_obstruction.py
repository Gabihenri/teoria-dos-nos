#!/usr/bin/env python3
"""AH.7.167: exact comparison of the 107-set and 106-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(107,m)-deficit(106,m)

def universal_bound(m:int)->int:
    if m<318:
        raise ValueError("the improved 107-set bound is asserted only for m>=318")
    return max((1<<m)-deficit(107,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(315,319)}
    assert all(values[str(m)]<0 for m in (315,316,317))
    assert values["318"]>0
    # Normalize by C(m,106): C(m,107)/C(m,106)=(m-106)/107
    # increases, while every lower ratio C(m,r)/C(m,106), r<106, decreases.
    for m in range(318,328):
        assert delta(m+1)*C(m,106)>delta(m)*C(m+1,106)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.167",
      "formula":"D107-D106=C(m,107)-C(m,106)-sum_{r=2}^{105}C(m,r)",
      "delta_315_to_318":values,
      "first_positive_threshold":318,
      "monotonicity":"After division by C(m,106), (m-106)/107 increases and every lower-binomial ratio C(m,r)/C(m,106), r<106, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D107,3*2^(m-2)) for m>=318, conditional on the inherited structural and singleton lemmas.",
      "bound_at_318":universal_bound(318),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":318,"deltas":values,"bound_at_318":result["bound_at_318"]}))
if __name__=="__main__": main()
