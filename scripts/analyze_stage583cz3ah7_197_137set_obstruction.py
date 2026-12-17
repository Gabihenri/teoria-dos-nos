#!/usr/bin/env python3
"""AH.7.197: exact comparison of the 137-set and 136-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(137,m)-deficit(136,m)

def universal_bound(m:int)->int:
    if m<408:
        raise ValueError("the improved 137-set bound is asserted only for m>=408")
    return max((1<<m)-deficit(137,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(405,409)}
    assert all(values[str(m)]<0 for m in (405,406,407))
    assert values["408"]>0
    for m in range(408,421):
        assert delta(m+1)*C(m,136)>delta(m)*C(m+1,136)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.197",
      "formula":"D137-D136=C(m,137)-C(m,136)-sum_{r=2}^{134}C(m,r)",
      "delta_405_to_408":values,
      "first_positive_threshold":408,
      "monotonicity":"After division by C(m,136), (m-136)/137 increases and every lower-binomial ratio C(m,r)/C(m,136), r<136, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D137,3*2^(m-2)) for m>=408, conditional on inherited structural and singleton lemmas.",
      "bound_at_408":universal_bound(408),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":408,"deltas":values,"bound_at_408":result["bound_at_408"]}))
if __name__=="__main__": main()
