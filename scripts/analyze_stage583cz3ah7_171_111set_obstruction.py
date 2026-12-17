#!/usr/bin/env python3
"""AH.7.171: exact comparison of the 111-set and 110-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(111,m)-deficit(110,m)

def universal_bound(m:int)->int:
    if m<330:
        raise ValueError("the improved 111-set bound is asserted only for m>=330")
    return max((1<<m)-deficit(111,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(327,331)}
    assert all(values[str(m)]<0 for m in (327,328,329))
    assert values["330"]>0
    # Normalize by C(m,110): C(m,111)/C(m,110)=(m-110)/111
    # increases, while C(m,r)/C(m,110) decreases for each r<110.
    for m in range(330,341):
        assert delta(m+1)*C(m,110)>delta(m)*C(m+1,110)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.171",
      "formula":"D111-D110=C(m,111)-C(m,110)-sum_{r=2}^{109}C(m,r)",
      "delta_327_to_330":values,
      "first_positive_threshold":330,
      "monotonicity":"After division by C(m,110), (m-110)/111 increases and every lower-binomial ratio C(m,r)/C(m,110), r<110, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D111,3*2^(m-2)) for m>=330, conditional on the inherited structural and singleton lemmas.",
      "bound_at_330":universal_bound(330),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":330,"deltas":values,"bound_at_330":result["bound_at_330"]}))
if __name__=="__main__": main()
