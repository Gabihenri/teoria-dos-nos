#!/usr/bin/env python3
"""AH.7.165: exact comparison of the 105-set and 104-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(105,m)-deficit(104,m)

def universal_bound(m:int)->int:
    if m<312:
        raise ValueError("the improved 105-set bound is asserted only for m>=312")
    return max((1<<m)-deficit(105,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(309,313)}
    assert all(values[str(m)]<0 for m in (309,310,311))
    assert values["312"]>0
    # Normalize by C(m,104): C(m,105)/C(m,104)=(m-104)/105
    # increases, while every lower ratio C(m,r)/C(m,104), r<104, decreases.
    for m in range(312,322):
        assert delta(m+1)*C(m,104)>delta(m)*C(m+1,104)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.165",
      "formula":"D105-D104=C(m,105)-C(m,104)-sum_{r=2}^{103}C(m,r)",
      "delta_309_to_312":values,
      "first_positive_threshold":312,
      "monotonicity":"After division by C(m,104), (m-104)/105 increases and every lower-binomial ratio C(m,r)/C(m,104), r<104, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D105,3*2^(m-2)) for m>=312, conditional on the inherited structural and singleton lemmas.",
      "bound_at_312":universal_bound(312),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":312,"deltas":values,"bound_at_312":result["bound_at_312"]}))
if __name__=="__main__": main()
