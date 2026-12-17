#!/usr/bin/env python3
"""AH.7.162: exact comparison of the 102-set and 101-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(102,m)-deficit(101,m)

def universal_bound(m:int)->int:
    if m<303:
        raise ValueError("the improved 102-set bound is asserted only for m>=303")
    return max((1<<m)-deficit(102,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(300,304)}
    assert all(values[str(m)]<0 for m in (300,301,302))
    assert values["303"]>0
    # Exact cross multiplication regression for normalized monotonicity.
    for m in range(303,313):
        assert delta(m+1)*C(m,101)>delta(m)*C(m+1,101)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.162",
      "formula":"D102-D101=C(m,102)-C(m,101)-sum_{r=2}^{100}C(m,r)",
      "delta_300_to_303":values,
      "first_positive_threshold":303,
      "monotonicity":"After division by C(m,101), every lower-binomial ratio C(m,r)/C(m,101), r<101, strictly decreases with m; hence the normalized delta strictly increases.",
      "universal_bound":"mu <= max(2^m-D102,3*2^(m-2)) for m>=303, conditional on the inherited structural and singleton lemmas.",
      "bound_at_303":universal_bound(303),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":303,"deltas":values,"bound_at_303":result["bound_at_303"]}))
if __name__=="__main__": main()
