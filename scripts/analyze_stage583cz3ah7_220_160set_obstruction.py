#!/usr/bin/env python3
"""AH.7.220: exact comparison of the 160-set and 159-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(160,m)-deficit(159,m)

def universal_bound(m:int)->int:
    if m<477:
        raise ValueError("the improved 160-set bound is asserted only for m>=477")
    return max((1<<m)-deficit(160,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(474,481)}
    assert all(values[str(m)]<0 for m in (474,475,476))
    assert values["477"]>0
    for m in range(477,490):
        assert delta(m+1)*C(m,159)>delta(m)*C(m+1,159)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.220",
      "formula":"D160-D159=C(m,160)-C(m,159)-sum_{r=2}^{158}C(m,r)",
      "delta_474_to_480":values,
      "first_positive_threshold":477,
      "monotonicity":"After division by C(m,159), (m-159)/160 increases and every lower-binomial ratio C(m,r)/C(m,159), r<159, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D160,3*2^(m-2)) for m>=477, conditional on inherited structural and singleton lemmas.",
      "bound_at_477":universal_bound(477),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":477,"deltas":values,"bound_at_477":result["bound_at_477"]}))
if __name__=="__main__": main()
