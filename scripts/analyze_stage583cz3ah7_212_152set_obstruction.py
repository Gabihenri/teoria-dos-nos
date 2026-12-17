#!/usr/bin/env python3
"""AH.7.212: exact comparison of the 152-set and 151-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(152,m)-deficit(151,m)

def universal_bound(m:int)->int:
    if m<453:
        raise ValueError("the improved 152-set bound is asserted only for m>=453")
    return max((1<<m)-deficit(152,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(450,457)}
    assert all(values[str(m)]<0 for m in (450,451,452))
    assert values["453"]>0
    for m in range(453,466):
        assert delta(m+1)*C(m,151)>delta(m)*C(m+1,151)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.212",
      "formula":"D152-D151=C(m,152)-C(m,151)-sum_{r=2}^{149}C(m,r)",
      "delta_450_to_456":values,
      "first_positive_threshold":453,
      "monotonicity":"After division by C(m,151), (m-151)/152 increases and every lower-binomial ratio C(m,r)/C(m,151), r<151, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D152,3*2^(m-2)) for m>=453, conditional on inherited structural and singleton lemmas.",
      "bound_at_453":universal_bound(453),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":453,"deltas":values,"bound_at_453":result["bound_at_453"]}))
if __name__=="__main__": main()
