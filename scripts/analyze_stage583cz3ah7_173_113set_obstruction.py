#!/usr/bin/env python3
"""AH.7.173: exact comparison of the 113-set and 112-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(113,m)-deficit(112,m)

def universal_bound(m:int)->int:
    if m<336:
        raise ValueError("the improved 113-set bound is asserted only for m>=336")
    return max((1<<m)-deficit(113,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(333,337)}
    assert all(values[str(m)]<0 for m in (333,334,335))
    assert values["336"]>0
    # Normalize by C(m,112): C(m,113)/C(m,112)=(m-112)/113.
    # Every lower ratio C(m,r)/C(m,112), r<112, decreases.
    for m in range(336,347):
        assert delta(m+1)*C(m,112)>delta(m)*C(m+1,112)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.173",
      "formula":"D113-D112=C(m,113)-C(m,112)-sum_{r=2}^{111}C(m,r)",
      "delta_333_to_336":values,
      "first_positive_threshold":336,
      "monotonicity":"After division by C(m,112), (m-112)/113 increases and every lower-binomial ratio C(m,r)/C(m,112), r<112, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D113,3*2^(m-2)) for m>=336, conditional on the inherited structural and singleton lemmas.",
      "bound_at_336":universal_bound(336),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":336,"deltas":values,"bound_at_336":result["bound_at_336"]}))
if __name__=="__main__": main()
