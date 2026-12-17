#!/usr/bin/env python3
"""AH.7.175: exact comparison of the 115-set and 114-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(115,m)-deficit(114,m)

def universal_bound(m:int)->int:
    if m<342:
        raise ValueError("the improved 115-set bound is asserted only for m>=342")
    return max((1<<m)-deficit(115,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(339,343)}
    assert all(values[str(m)]<0 for m in (339,340,341))
    assert values["342"]>0
    # Normalize by C(m,114): C(m,115)/C(m,114)=(m-114)/115.
    # For r<114, C(m,r)/C(m,114) decreases with m.
    for m in range(342,355):
        assert delta(m+1)*C(m,114)>delta(m)*C(m+1,114)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.175",
      "formula":"D115-D114=C(m,115)-C(m,114)-sum_{r=2}^{113}C(m,r)",
      "delta_339_to_342":values,
      "first_positive_threshold":342,
      "monotonicity":"After division by C(m,114), (m-114)/115 increases and every lower-binomial ratio C(m,r)/C(m,114), r<114, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D115,3*2^(m-2)) for m>=342, conditional on the inherited structural and singleton lemmas.",
      "bound_at_342":universal_bound(342),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":342,"deltas":values,"bound_at_342":result["bound_at_342"]}))
if __name__=="__main__": main()
