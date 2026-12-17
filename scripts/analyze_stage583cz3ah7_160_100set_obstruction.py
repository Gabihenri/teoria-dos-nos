#!/usr/bin/env python3
"""AH.7.160: exact comparison of the 100-set and 99-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(100,m)-deficit(99,m)

def universal_bound(m:int)->int:
    if m<297:
        raise ValueError("the improved 100-set bound is asserted only for m>=297")
    return max((1<<m)-deficit(100,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(294,298)}
    assert all(values[str(m)]<0 for m in (294,295,296))
    assert values["297"]>0
    # Exact ratio monotonicity: each C(m,r)/C(m,100), r<100,
    # strictly decreases as m increases.
    ratios=[]
    for m in range(297,307):
        ratios.append(delta(m)/C(m,100))
    assert all(x<y for x,y in zip(ratios,ratios[1:]))
    return values,ratios

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values,ratios=audit()
    result={
      "stage":"AH.7.160",
      "formula":"D100-D99=C(m,100)-C(m,99)-sum_{r=2}^{98}C(m,r)",
      "delta_294_to_297":values,
      "first_positive_threshold":297,
      "monotonicity":"After division by C(m,100), each lower-binomial ratio C(m,r)/C(m,100) strictly decreases; hence normalized delta strictly increases.",
      "universal_bound":"mu <= max(2^m-D100,3*2^(m-2)) for m>=297, conditional on the inherited structural and singleton lemmas.",
      "bound_at_297":universal_bound(297),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":297,"deltas":values,"bound_at_297":result["bound_at_297"]}))
if __name__=="__main__": main()
