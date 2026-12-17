#!/usr/bin/env python3
"""AH.7.202: exact comparison of the 142-set and 141-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(142,m)-deficit(141,m)

def universal_bound(m:int)->int:
    if m<423:
        raise ValueError("the improved 142-set bound is asserted only for m>=423")
    return max((1<<m)-deficit(142,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(420,426)}
    assert all(values[str(m)]<0 for m in (420,421,422))
    assert values["423"]>0
    for m in range(423,436):
        assert delta(m+1)*C(m,141)>delta(m)*C(m+1,141)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.202",
      "formula":"D142-D141=C(m,142)-C(m,141)-sum_{r=2}^{139}C(m,r)",
      "delta_420_to_425":values,
      "first_positive_threshold":423,
      "monotonicity":"After division by C(m,141), (m-141)/142 increases and every lower-binomial ratio C(m,r)/C(m,141), r<141, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D142,3*2^(m-2)) for m>=423, conditional on inherited structural and singleton lemmas.",
      "bound_at_423":universal_bound(423),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":423,"deltas":values,"bound_at_423":result["bound_at_423"]}))
if __name__=="__main__": main()
