#!/usr/bin/env python3
"""AH.7.225: exact comparison of the 165-set and 164-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(165,m)-deficit(164,m)

def universal_bound(m:int)->int:
    if m<492:
        raise ValueError("the improved 165-set bound is asserted only for m>=492")
    return max((1<<m)-deficit(165,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(489,496)}
    assert all(values[str(m)]<0 for m in (489,490,491))
    assert values["492"]>0
    for m in range(492,505):
        assert delta(m+1)*C(m,164)>delta(m)*C(m+1,164)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.225",
      "formula":"D165-D164=C(m,165)-C(m,164)-sum_{r=2}^{163}C(m,r)",
      "delta_489_to_495":values,
      "first_positive_threshold":492,
      "monotonicity":"After division by C(m,164), (m-164)/165 increases and every lower-binomial ratio C(m,r)/C(m,164), r<164, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D165,3*2^(m-2)) for m>=492, conditional on inherited structural and singleton lemmas.",
      "bound_at_492":universal_bound(492),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":492,"deltas":values,"bound_at_492":result["bound_at_492"]}))
if __name__=="__main__": main()
