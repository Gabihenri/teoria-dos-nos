#!/usr/bin/env python3
"""AH.7.170: exact comparison of the 110-set and 109-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(110,m)-deficit(109,m)

def universal_bound(m:int)->int:
    if m<327:
        raise ValueError("the improved 110-set bound is asserted only for m>=327")
    return max((1<<m)-deficit(110,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(324,328)}
    assert all(values[str(m)]<0 for m in (324,325,326))
    assert values["327"]>0
    # Normalize by C(m,109): C(m,110)/C(m,109)=(m-109)/110
    # increases, while every lower ratio C(m,r)/C(m,109), r<109, decreases.
    for m in range(327,337):
        assert delta(m+1)*C(m,109)>delta(m)*C(m+1,109)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.170",
      "formula":"D110-D109=C(m,110)-C(m,109)-sum_{r=2}^{108}C(m,r)",
      "delta_324_to_327":values,
      "first_positive_threshold":327,
      "monotonicity":"After division by C(m,109), (m-109)/110 increases and every lower-binomial ratio C(m,r)/C(m,109), r<109, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D110,3*2^(m-2)) for m>=327, conditional on the inherited structural and singleton lemmas.",
      "bound_at_327":universal_bound(327),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":327,"deltas":values,"bound_at_327":result["bound_at_327"]}))
if __name__=="__main__": main()
