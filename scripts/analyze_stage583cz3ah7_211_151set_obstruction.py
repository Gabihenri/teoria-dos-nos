#!/usr/bin/env python3
"""AH.7.211: exact comparison of the 151-set and 150-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(151,m)-deficit(150,m)

def universal_bound(m:int)->int:
    if m<450:
        raise ValueError("the improved 151-set bound is asserted only for m>=450")
    return max((1<<m)-deficit(151,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(447,454)}
    assert all(values[str(m)]<0 for m in (447,448,449))
    assert values["450"]>0
    for m in range(450,463):
        assert delta(m+1)*C(m,150)>delta(m)*C(m+1,150)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.211",
      "formula":"D151-D150=C(m,151)-C(m,150)-sum_{r=2}^{148}C(m,r)",
      "delta_447_to_453":values,
      "first_positive_threshold":450,
      "monotonicity":"After division by C(m,150), (m-150)/151 increases and every lower-binomial ratio C(m,r)/C(m,150), r<150, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D151,3*2^(m-2)) for m>=450, conditional on inherited structural and singleton lemmas.",
      "bound_at_450":universal_bound(450),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":450,"deltas":values,"bound_at_450":result["bound_at_450"]}))
if __name__=="__main__": main()
