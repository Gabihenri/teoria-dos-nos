#!/usr/bin/env python3
"""AH.7.231: exact comparison of the 171-set and 170-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(171,m)-deficit(170,m)

def universal_bound(m:int)->int:
    if m<510:
        raise ValueError("the improved 171-set bound is asserted only for m>=510")
    return max((1<<m)-deficit(171,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(507,514)}
    assert all(values[str(m)]<0 for m in (507,508,509))
    assert values["510"]>0
    for m in range(510,523):
        assert delta(m+1)*C(m,170)>delta(m)*C(m+1,170)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.231",
      "formula":"D171-D170=C(m,171)-C(m,170)-sum_{r=2}^{169}C(m,r)",
      "delta_507_to_513":values,
      "first_positive_threshold":510,
      "monotonicity":"After division by C(m,170), (m-170)/171 increases and every lower-binomial ratio C(m,r)/C(m,170), r<170, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D171,3*2^(m-2)) for m>=510, conditional on inherited structural and singleton lemmas.",
      "bound_at_510":universal_bound(510),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":510,"deltas":values,"bound_at_510":result["bound_at_510"]}))
if __name__=="__main__": main()
