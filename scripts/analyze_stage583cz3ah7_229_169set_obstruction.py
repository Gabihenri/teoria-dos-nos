#!/usr/bin/env python3
"""AH.7.229: exact comparison of the 169-set and 168-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(169,m)-deficit(168,m)

def universal_bound(m:int)->int:
    if m<504:
        raise ValueError("the improved 169-set bound is asserted only for m>=504")
    return max((1<<m)-deficit(169,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(501,508)}
    assert all(values[str(m)]<0 for m in (501,502,503))
    assert values["504"]>0
    for m in range(504,517):
        assert delta(m+1)*C(m,168)>delta(m)*C(m+1,168)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.229",
      "formula":"D169-D168=C(m,169)-C(m,168)-sum_{r=2}^{167}C(m,r)",
      "delta_501_to_507":values,
      "first_positive_threshold":504,
      "monotonicity":"After division by C(m,168), (m-168)/169 increases and every lower-binomial ratio C(m,r)/C(m,168), r<168, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D169,3*2^(m-2)) for m>=504, conditional on inherited structural and singleton lemmas.",
      "bound_at_504":universal_bound(504),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":504,"deltas":values,"bound_at_504":result["bound_at_504"]}))
if __name__=="__main__": main()
