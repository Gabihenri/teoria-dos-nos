#!/usr/bin/env python3
"""AH.7.164: exact comparison of the 104-set and 103-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(104,m)-deficit(103,m)

def universal_bound(m:int)->int:
    if m<309:
        raise ValueError("the improved 104-set bound is asserted only for m>=309")
    return max((1<<m)-deficit(104,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(306,310)}
    assert all(values[str(m)]<0 for m in (306,307,308))
    assert values["309"]>0
    # Normalize by C(m,103): C(m,104)/C(m,103)=(m-103)/104
    # increases, while every lower ratio C(m,r)/C(m,103), r<103, decreases.
    for m in range(309,319):
        assert delta(m+1)*C(m,103)>delta(m)*C(m+1,103)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.164",
      "formula":"D104-D103=C(m,104)-C(m,103)-sum_{r=2}^{102}C(m,r)",
      "delta_306_to_309":values,
      "first_positive_threshold":309,
      "monotonicity":"After division by C(m,103), (m-103)/104 increases and every lower-binomial ratio C(m,r)/C(m,103), r<103, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D104,3*2^(m-2)) for m>=309, conditional on the inherited structural and singleton lemmas.",
      "bound_at_309":universal_bound(309),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":309,"deltas":values,"bound_at_309":result["bound_at_309"]}))
if __name__=="__main__": main()
