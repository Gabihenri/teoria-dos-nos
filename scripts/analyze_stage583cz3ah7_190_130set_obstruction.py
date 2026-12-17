#!/usr/bin/env python3
"""AH.7.190: exact comparison of the 130-set and 129-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(130,m)-deficit(129,m)

def universal_bound(m:int)->int:
    if m<387:
        raise ValueError("the improved 130-set bound is asserted only for m>=387")
    return max((1<<m)-deficit(130,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(384,388)}
    assert all(values[str(m)]<0 for m in (384,385,386))
    assert values["387"]>0
    # Normalize by C(m,129): C(m,130)/C(m,129)=(m-129)/130.
    # For r<129, C(m,r)/C(m,129) decreases with m.
    for m in range(387,400):
        assert delta(m+1)*C(m,129)>delta(m)*C(m+1,129)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.190",
      "formula":"D130-D129=C(m,130)-C(m,129)-sum_{r=2}^{127}C(m,r)",
      "delta_384_to_387":values,
      "first_positive_threshold":387,
      "monotonicity":"After division by C(m,129), (m-129)/130 increases and every lower-binomial ratio C(m,r)/C(m,129), r<129, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D130,3*2^(m-2)) for m>=387, conditional on the inherited structural and singleton lemmas.",
      "bound_at_387":universal_bound(387),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":387,"deltas":values,"bound_at_387":result["bound_at_387"]}))
if __name__=="__main__": main()
