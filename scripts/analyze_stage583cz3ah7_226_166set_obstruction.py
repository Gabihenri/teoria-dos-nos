#!/usr/bin/env python3
"""AH.7.226: exact comparison of the 166-set and 165-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(166,m)-deficit(165,m)

def universal_bound(m:int)->int:
    if m<495:
        raise ValueError("the improved 166-set bound is asserted only for m>=495")
    return max((1<<m)-deficit(166,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(492,499)}
    assert all(values[str(m)]<0 for m in (492,493,494))
    assert values["495"]>0
    for m in range(495,508):
        assert delta(m+1)*C(m,165)>delta(m)*C(m+1,165)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.226",
      "formula":"D166-D165=C(m,166)-C(m,165)-sum_{r=2}^{164}C(m,r)",
      "delta_492_to_498":values,
      "first_positive_threshold":495,
      "monotonicity":"After division by C(m,165), (m-165)/166 increases and every lower-binomial ratio C(m,r)/C(m,165), r<165, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D166,3*2^(m-2)) for m>=495, conditional on inherited structural and singleton lemmas.",
      "bound_at_495":universal_bound(495),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":495,"deltas":values,"bound_at_495":result["bound_at_495"]}))
if __name__=="__main__": main()
