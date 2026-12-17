#!/usr/bin/env python3
"""AH.7.189: exact comparison of the 129-set and 128-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(129,m)-deficit(128,m)

def universal_bound(m:int)->int:
    if m<384:
        raise ValueError("the improved 129-set bound is asserted only for m>=384")
    return max((1<<m)-deficit(129,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(381,385)}
    assert all(values[str(m)]<0 for m in (381,382,383))
    assert values["384"]>0
    # Normalize by C(m,128): C(m,129)/C(m,128)=(m-128)/129.
    # For r<128, C(m,r)/C(m,128) decreases with m.
    for m in range(384,397):
        assert delta(m+1)*C(m,128)>delta(m)*C(m+1,128)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.189",
      "formula":"D129-D128=C(m,129)-C(m,128)-sum_{r=2}^{126}C(m,r)",
      "delta_381_to_384":values,
      "first_positive_threshold":384,
      "monotonicity":"After division by C(m,128), (m-128)/129 increases and every lower-binomial ratio C(m,r)/C(m,128), r<128, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D129,3*2^(m-2)) for m>=384, conditional on the inherited structural and singleton lemmas.",
      "bound_at_384":universal_bound(384),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":384,"deltas":values,"bound_at_384":result["bound_at_384"]}))
if __name__=="__main__": main()
