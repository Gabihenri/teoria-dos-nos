#!/usr/bin/env python3
"""AH.7.209: exact comparison of the 149-set and 148-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(149,m)-deficit(148,m)

def universal_bound(m:int)->int:
    if m<444:
        raise ValueError("the improved 149-set bound is asserted only for m>=444")
    return max((1<<m)-deficit(149,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(441,448)}
    assert all(values[str(m)]<0 for m in (441,442,443))
    assert values["444"]>0
    for m in range(444,457):
        assert delta(m+1)*C(m,148)>delta(m)*C(m+1,148)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.209",
      "formula":"D149-D148=C(m,149)-C(m,148)-sum_{r=2}^{146}C(m,r)",
      "delta_441_to_447":values,
      "first_positive_threshold":444,
      "monotonicity":"After division by C(m,148), (m-148)/149 increases and every lower-binomial ratio C(m,r)/C(m,148), r<148, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D149,3*2^(m-2)) for m>=444, conditional on inherited structural and singleton lemmas.",
      "bound_at_444":universal_bound(444),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":444,"deltas":values,"bound_at_444":result["bound_at_444"]}))
if __name__=="__main__": main()
