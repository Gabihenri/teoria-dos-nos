#!/usr/bin/env python3
"""AH.7.199: exact comparison of the 139-set and 138-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(139,m)-deficit(138,m)

def universal_bound(m:int)->int:
    if m<414:
        raise ValueError("the improved 139-set bound is asserted only for m>=414")
    return max((1<<m)-deficit(139,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(411,415)}
    assert all(values[str(m)]<0 for m in (411,412,413))
    assert values["414"]>0
    for m in range(414,427):
        assert delta(m+1)*C(m,138)>delta(m)*C(m+1,138)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.199",
      "formula":"D139-D138=C(m,139)-C(m,138)-sum_{r=2}^{136}C(m,r)",
      "delta_411_to_414":values,
      "first_positive_threshold":414,
      "monotonicity":"After division by C(m,138), (m-138)/139 increases and every lower-binomial ratio C(m,r)/C(m,138), r<138, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D139,3*2^(m-2)) for m>=414, conditional on inherited structural and singleton lemmas.",
      "bound_at_414":universal_bound(414),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":414,"deltas":values,"bound_at_414":result["bound_at_414"]}))
if __name__=="__main__": main()
