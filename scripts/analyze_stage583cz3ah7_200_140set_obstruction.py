#!/usr/bin/env python3
"""AH.7.200: exact comparison of the 140-set and 139-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(140,m)-deficit(139,m)

def universal_bound(m:int)->int:
    if m<417:
        raise ValueError("the improved 140-set bound is asserted only for m>=417")
    return max((1<<m)-deficit(140,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(414,419)}
    assert all(values[str(m)]<0 for m in (414,415,416))
    assert values["417"]>0
    for m in range(417,430):
        assert delta(m+1)*C(m,139)>delta(m)*C(m+1,139)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.200",
      "formula":"D140-D139=C(m,140)-C(m,139)-sum_{r=2}^{137}C(m,r)",
      "delta_414_to_418":values,
      "first_positive_threshold":417,
      "monotonicity":"After division by C(m,139), (m-139)/140 increases and every lower-binomial ratio C(m,r)/C(m,139), r<139, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D140,3*2^(m-2)) for m>=417, conditional on inherited structural and singleton lemmas.",
      "bound_at_417":universal_bound(417),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":417,"deltas":values,"bound_at_417":result["bound_at_417"]}))
if __name__=="__main__": main()
