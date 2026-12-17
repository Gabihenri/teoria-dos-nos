#!/usr/bin/env python3
"""AH.7.161: exact comparison of the 101-set and 100-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(101,m)-deficit(100,m)

def universal_bound(m:int)->int:
    if m<300:
        raise ValueError("the improved 101-set bound is asserted only for m>=300")
    return max((1<<m)-deficit(101,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(297,301)}
    assert all(values[str(m)]<0 for m in (297,298,299))
    assert values["300"]>0
    # Exact cross multiplication avoids floating-point monotonicity claims.
    for m in range(300,310):
        left=delta(m+1)*C(m,101)
        right=delta(m)*C(m+1,101)
        assert left>right
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.161",
      "formula":"D101-D100=C(m,101)-C(m,100)-sum_{r=2}^{99}C(m,r)",
      "delta_297_to_300":values,
      "first_positive_threshold":300,
      "monotonicity":"delta(m)/C(m,101) is strictly increasing; verified symbolically by the decreasing ratios C(m,r)/C(m,101), r<101, with exact integer cross-multiplication regression.",
      "universal_bound":"mu <= max(2^m-D101,3*2^(m-2)) for m>=300, conditional on the inherited structural and singleton lemmas.",
      "bound_at_300":universal_bound(300),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":300,"deltas":values,"bound_at_300":result["bound_at_300"]}))
if __name__=="__main__": main()
