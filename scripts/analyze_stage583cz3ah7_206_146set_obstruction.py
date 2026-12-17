#!/usr/bin/env python3
"""AH.7.206: exact comparison of the 146-set and 145-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(146,m)-deficit(145,m)

def universal_bound(m:int)->int:
    if m<435:
        raise ValueError("the improved 146-set bound is asserted only for m>=435")
    return max((1<<m)-deficit(146,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(432,438)}
    assert all(values[str(m)]<0 for m in (432,433,434))
    assert values["435"]>0
    for m in range(435,448):
        assert delta(m+1)*C(m,145)>delta(m)*C(m+1,145)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.206",
      "formula":"D146-D145=C(m,146)-C(m,145)-sum_{r=2}^{143}C(m,r)",
      "delta_432_to_437":values,
      "first_positive_threshold":435,
      "monotonicity":"After division by C(m,145), (m-145)/146 increases and every lower-binomial ratio C(m,r)/C(m,145), r<145, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D146,3*2^(m-2)) for m>=435, conditional on inherited structural and singleton lemmas.",
      "bound_at_435":universal_bound(435),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":435,"deltas":values,"bound_at_435":result["bound_at_435"]}))
if __name__=="__main__": main()
