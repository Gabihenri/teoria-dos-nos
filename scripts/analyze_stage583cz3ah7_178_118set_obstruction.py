#!/usr/bin/env python3
"""AH.7.178: exact comparison of the 118-set and 117-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(118,m)-deficit(117,m)

def universal_bound(m:int)->int:
    if m<351:
        raise ValueError("the improved 118-set bound is asserted only for m>=351")
    return max((1<<m)-deficit(118,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(348,352)}
    assert all(values[str(m)]<0 for m in (348,349,350))
    assert values["351"]>0
    # Normalize by C(m,117): C(m,118)/C(m,117)=(m-117)/118.
    # For r<117, C(m,r)/C(m,117) decreases with m.
    for m in range(351,364):
        assert delta(m+1)*C(m,117)>delta(m)*C(m+1,117)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.178",
      "formula":"D118-D117=C(m,118)-C(m,117)-sum_{r=2}^{115}C(m,r)",
      "delta_348_to_351":values,
      "first_positive_threshold":351,
      "monotonicity":"After division by C(m,117), (m-117)/118 increases and every lower-binomial ratio C(m,r)/C(m,117), r<117, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D118,3*2^(m-2)) for m>=351, conditional on the inherited structural and singleton lemmas.",
      "bound_at_351":universal_bound(351),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":351,"deltas":values,"bound_at_351":result["bound_at_351"]}))
if __name__=="__main__": main()
