#!/usr/bin/env python3
"""AH.7.186: exact comparison of the 126-set and 125-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(126,m)-deficit(125,m)

def universal_bound(m:int)->int:
    if m<375:
        raise ValueError("the improved 126-set bound is asserted only for m>=375")
    return max((1<<m)-deficit(126,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(372,376)}
    assert all(values[str(m)]<0 for m in (372,373,374))
    assert values["375"]>0
    # Normalize by C(m,125): C(m,126)/C(m,125)=(m-125)/126.
    # For r<125, C(m,r)/C(m,125) decreases with m.
    for m in range(375,388):
        assert delta(m+1)*C(m,125)>delta(m)*C(m+1,125)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.186",
      "formula":"D126-D125=C(m,126)-C(m,125)-sum_{r=2}^{123}C(m,r)",
      "delta_372_to_375":values,
      "first_positive_threshold":375,
      "monotonicity":"After division by C(m,125), (m-125)/126 increases and every lower-binomial ratio C(m,r)/C(m,125), r<125, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D126,3*2^(m-2)) for m>=375, conditional on the inherited structural and singleton lemmas.",
      "bound_at_375":universal_bound(375),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":375,"deltas":values,"bound_at_375":result["bound_at_375"]}))
if __name__=="__main__": main()
