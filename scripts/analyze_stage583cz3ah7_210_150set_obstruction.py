#!/usr/bin/env python3
"""AH.7.210: exact comparison of the 150-set and 149-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(150,m)-deficit(149,m)

def universal_bound(m:int)->int:
    if m<447:
        raise ValueError("the improved 150-set bound is asserted only for m>=447")
    return max((1<<m)-deficit(150,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(444,451)}
    assert all(values[str(m)]<0 for m in (444,445,446))
    assert values["447"]>0
    for m in range(447,460):
        assert delta(m+1)*C(m,149)>delta(m)*C(m+1,149)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.210",
      "formula":"D150-D149=C(m,150)-C(m,149)-sum_{r=2}^{147}C(m,r)",
      "delta_444_to_450":values,
      "first_positive_threshold":447,
      "monotonicity":"After division by C(m,149), (m-149)/150 increases and every lower-binomial ratio C(m,r)/C(m,149), r<149, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D150,3*2^(m-2)) for m>=447, conditional on inherited structural and singleton lemmas.",
      "bound_at_447":universal_bound(447),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":447,"deltas":values,"bound_at_447":result["bound_at_447"]}))
if __name__=="__main__": main()
