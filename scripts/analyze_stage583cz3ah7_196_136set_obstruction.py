#!/usr/bin/env python3
"""AH.7.196: exact comparison of the 136-set and 135-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(136,m)-deficit(135,m)

def universal_bound(m:int)->int:
    if m<405:
        raise ValueError("the improved 136-set bound is asserted only for m>=405")
    return max((1<<m)-deficit(136,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(402,406)}
    assert all(values[str(m)]<0 for m in (402,403,404))
    assert values["405"]>0
    for m in range(405,418):
        assert delta(m+1)*C(m,135)>delta(m)*C(m+1,135)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.196",
      "formula":"D136-D135=C(m,136)-C(m,135)-sum_{r=2}^{133}C(m,r)",
      "delta_402_to_405":values,
      "first_positive_threshold":405,
      "monotonicity":"After division by C(m,135), (m-135)/136 increases and every lower-binomial ratio C(m,r)/C(m,135), r<135, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D136,3*2^(m-2)) for m>=405, conditional on inherited structural and singleton lemmas.",
      "bound_at_405":universal_bound(405),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":405,"deltas":values,"bound_at_405":result["bound_at_405"]}))
if __name__=="__main__": main()
