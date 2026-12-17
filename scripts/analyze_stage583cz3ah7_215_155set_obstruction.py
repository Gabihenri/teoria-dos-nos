#!/usr/bin/env python3
"""AH.7.215: exact comparison of the 155-set and 154-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(155,m)-deficit(154,m)

def universal_bound(m:int)->int:
    if m<462:
        raise ValueError("the improved 155-set bound is asserted only for m>=462")
    return max((1<<m)-deficit(155,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(459,466)}
    assert all(values[str(m)]<0 for m in (459,460,461))
    assert values["462"]>0
    for m in range(462,475):
        assert delta(m+1)*C(m,154)>delta(m)*C(m+1,154)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.215",
      "formula":"D155-D154=C(m,155)-C(m,154)-sum_{r=2}^{153}C(m,r)",
      "delta_459_to_465":values,
      "first_positive_threshold":462,
      "monotonicity":"After division by C(m,154), (m-154)/155 increases and every lower-binomial ratio C(m,r)/C(m,154), r<154, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D155,3*2^(m-2)) for m>=462, conditional on inherited structural and singleton lemmas.",
      "bound_at_462":universal_bound(462),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":462,"deltas":values,"bound_at_462":result["bound_at_462"]}))
if __name__=="__main__": main()
