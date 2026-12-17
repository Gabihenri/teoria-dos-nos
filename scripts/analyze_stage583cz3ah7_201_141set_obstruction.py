#!/usr/bin/env python3
"""AH.7.201: exact comparison of the 141-set and 140-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(141,m)-deficit(140,m)

def universal_bound(m:int)->int:
    if m<420:
        raise ValueError("the improved 141-set bound is asserted only for m>=420")
    return max((1<<m)-deficit(141,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(417,422)}
    assert all(values[str(m)]<0 for m in (417,418,419))
    assert values["420"]>0
    for m in range(420,433):
        assert delta(m+1)*C(m,140)>delta(m)*C(m+1,140)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.201",
      "formula":"D141-D140=C(m,141)-C(m,140)-sum_{r=2}^{138}C(m,r)",
      "delta_417_to_421":values,
      "first_positive_threshold":420,
      "monotonicity":"After division by C(m,140), (m-140)/141 increases and every lower-binomial ratio C(m,r)/C(m,140), r<140, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D141,3*2^(m-2)) for m>=420, conditional on inherited structural and singleton lemmas.",
      "bound_at_420":universal_bound(420),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":420,"deltas":values,"bound_at_420":result["bound_at_420"]}))
if __name__=="__main__": main()
