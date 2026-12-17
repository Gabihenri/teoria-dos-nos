#!/usr/bin/env python3
"""AH.7.228: exact comparison of the 168-set and 167-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(168,m)-deficit(167,m)

def universal_bound(m:int)->int:
    if m<501:
        raise ValueError("the improved 168-set bound is asserted only for m>=501")
    return max((1<<m)-deficit(168,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(498,505)}
    assert all(values[str(m)]<0 for m in (498,499,500))
    assert values["501"]>0
    for m in range(501,514):
        assert delta(m+1)*C(m,167)>delta(m)*C(m+1,167)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.228",
      "formula":"D168-D167=C(m,168)-C(m,167)-sum_{r=2}^{166}C(m,r)",
      "delta_498_to_504":values,
      "first_positive_threshold":501,
      "monotonicity":"After division by C(m,167), (m-167)/168 increases and every lower-binomial ratio C(m,r)/C(m,167), r<167, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D168,3*2^(m-2)) for m>=501, conditional on inherited structural and singleton lemmas.",
      "bound_at_501":universal_bound(501),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":501,"deltas":values,"bound_at_501":result["bound_at_501"]}))
if __name__=="__main__": main()
