#!/usr/bin/env python3
"""AH.7.176: exact comparison of the 116-set and 115-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(116,m)-deficit(115,m)

def universal_bound(m:int)->int:
    if m<345:
        raise ValueError("the improved 116-set bound is asserted only for m>=345")
    return max((1<<m)-deficit(116,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(342,346)}
    assert all(values[str(m)]<0 for m in (342,343,344))
    assert values["345"]>0
    # Normalize by C(m,115): C(m,116)/C(m,115)=(m-115)/116.
    # For r<115, C(m,r)/C(m,115) decreases with m.
    for m in range(345,358):
        assert delta(m+1)*C(m,115)>delta(m)*C(m+1,115)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.176",
      "formula":"D116-D115=C(m,116)-C(m,115)-sum_{r=2}^{114}C(m,r)",
      "delta_342_to_345":values,
      "first_positive_threshold":345,
      "monotonicity":"After division by C(m,115), (m-115)/116 increases and every lower-binomial ratio C(m,r)/C(m,115), r<115, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D116,3*2^(m-2)) for m>=345, conditional on the inherited structural and singleton lemmas.",
      "bound_at_345":universal_bound(345),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":345,"deltas":values,"bound_at_345":result["bound_at_345"]}))
if __name__=="__main__": main()
