#!/usr/bin/env python3
"""AH.7.169: exact comparison of the 109-set and 108-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(109,m)-deficit(108,m)

def universal_bound(m:int)->int:
    if m<324:
        raise ValueError("the improved 109-set bound is asserted only for m>=324")
    return max((1<<m)-deficit(109,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(321,325)}
    assert all(values[str(m)]<0 for m in (321,322,323))
    assert values["324"]>0
    # Normalize by C(m,108): C(m,109)/C(m,108)=(m-108)/109
    # increases, while every lower ratio C(m,r)/C(m,108), r<108, decreases.
    for m in range(324,334):
        assert delta(m+1)*C(m,108)>delta(m)*C(m+1,108)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.169",
      "formula":"D109-D108=C(m,109)-C(m,108)-sum_{r=2}^{107}C(m,r)",
      "delta_321_to_324":values,
      "first_positive_threshold":324,
      "monotonicity":"After division by C(m,108), (m-108)/109 increases and every lower-binomial ratio C(m,r)/C(m,108), r<108, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D109,3*2^(m-2)) for m>=324, conditional on the inherited structural and singleton lemmas.",
      "bound_at_324":universal_bound(324),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":324,"deltas":values,"bound_at_324":result["bound_at_324"]}))
if __name__=="__main__": main()
