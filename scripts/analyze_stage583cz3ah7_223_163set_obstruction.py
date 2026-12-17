#!/usr/bin/env python3
"""AH.7.223: exact comparison of the 163-set and 162-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(163,m)-deficit(162,m)

def universal_bound(m:int)->int:
    if m<486:
        raise ValueError("the improved 163-set bound is asserted only for m>=486")
    return max((1<<m)-deficit(163,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(483,490)}
    assert all(values[str(m)]<0 for m in (483,484,485))
    assert values["486"]>0
    for m in range(486,499):
        assert delta(m+1)*C(m,162)>delta(m)*C(m+1,162)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.223",
      "formula":"D163-D162=C(m,163)-C(m,162)-sum_{r=2}^{161}C(m,r)",
      "delta_483_to_489":values,
      "first_positive_threshold":486,
      "monotonicity":"After division by C(m,162), (m-162)/163 increases and every lower-binomial ratio C(m,r)/C(m,162), r<162, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D163,3*2^(m-2)) for m>=486, conditional on inherited structural and singleton lemmas.",
      "bound_at_486":universal_bound(486),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":486,"deltas":values,"bound_at_486":result["bound_at_486"]}))
if __name__=="__main__": main()
