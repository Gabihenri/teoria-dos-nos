#!/usr/bin/env python3
"""AH.7.193: exact comparison of the 133-set and 132-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(133,m)-deficit(132,m)

def universal_bound(m:int)->int:
    if m<396:
        raise ValueError("the improved 133-set bound is asserted only for m>=396")
    return max((1<<m)-deficit(133,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(393,397)}
    assert all(values[str(m)]<0 for m in (393,394,395))
    assert values["396"]>0
    for m in range(396,409):
        assert delta(m+1)*C(m,132)>delta(m)*C(m+1,132)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.193",
      "formula":"D133-D132=C(m,133)-C(m,132)-sum_{r=2}^{130}C(m,r)",
      "delta_393_to_396":values,
      "first_positive_threshold":396,
      "monotonicity":"After division by C(m,132), (m-132)/133 increases and every lower-binomial ratio C(m,r)/C(m,132), r<132, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D133,3*2^(m-2)) for m>=396, conditional on inherited structural and singleton lemmas.",
      "bound_at_396":universal_bound(396),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":396,"deltas":values,"bound_at_396":result["bound_at_396"]}))
if __name__=="__main__": main()
