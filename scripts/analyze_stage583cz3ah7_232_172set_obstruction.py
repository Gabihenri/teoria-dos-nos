#!/usr/bin/env python3
"""AH.7.232: exact comparison of the 172-set and 171-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(172,m)-deficit(171,m)

def universal_bound(m:int)->int:
    if m<513:
        raise ValueError("the improved 172-set bound is asserted only for m>=513")
    return max((1<<m)-deficit(172,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(510,517)}
    assert all(values[str(m)]<0 for m in (510,511,512))
    assert values["513"]>0
    for m in range(513,526):
        assert delta(m+1)*C(m,171)>delta(m)*C(m+1,171)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.232",
      "formula":"D172-D171=C(m,172)-C(m,171)-sum_{r=2}^{170}C(m,r)",
      "delta_510_to_516":values,
      "first_positive_threshold":513,
      "monotonicity":"After division by C(m,171), (m-171)/172 increases and every lower-binomial ratio C(m,r)/C(m,171), r<171, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D172,3*2^(m-2)) for m>=513, conditional on inherited structural and singleton lemmas.",
      "bound_at_513":universal_bound(513),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":513,"deltas":values,"bound_at_513":result["bound_at_513"]}))
if __name__=="__main__": main()
