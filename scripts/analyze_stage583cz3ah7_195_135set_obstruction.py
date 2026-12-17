#!/usr/bin/env python3
"""AH.7.195: exact comparison of the 135-set and 134-set deficits; JSON output newline verified."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(135,m)-deficit(134,m)

def universal_bound(m:int)->int:
    if m<402:
        raise ValueError("the improved 135-set bound is asserted only for m>=402")
    return max((1<<m)-deficit(135,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(399,403)}
    assert all(values[str(m)]<0 for m in (399,400,401))
    assert values["402"]>0
    for m in range(402,415):
        assert delta(m+1)*C(m,134)>delta(m)*C(m+1,134)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.195",
      "formula":"D135-D134=C(m,135)-C(m,134)-sum_{r=2}^{132}C(m,r)",
      "delta_399_to_402":values,
      "first_positive_threshold":402,
      "monotonicity":"After division by C(m,134), (m-134)/135 increases and every lower-binomial ratio C(m,r)/C(m,134), r<134, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D135,3*2^(m-2)) for m>=402, conditional on inherited structural and singleton lemmas.",
      "bound_at_402":universal_bound(402),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":402,"deltas":values,"bound_at_402":result["bound_at_402"]}))
if __name__=="__main__": main()
