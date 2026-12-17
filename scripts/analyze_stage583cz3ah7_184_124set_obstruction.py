#!/usr/bin/env python3
"""AH.7.184: exact comparison of the 124-set and 123-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(124,m)-deficit(123,m)

def universal_bound(m:int)->int:
    if m<369:
        raise ValueError("the improved 124-set bound is asserted only for m>=369")
    return max((1<<m)-deficit(124,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(366,370)}
    assert all(values[str(m)]<0 for m in (366,367,368))
    assert values["369"]>0
    # Normalize by C(m,123): C(m,124)/C(m,123)=(m-123)/124.
    # For r<123, C(m,r)/C(m,123) decreases with m.
    for m in range(369,382):
        assert delta(m+1)*C(m,123)>delta(m)*C(m+1,123)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.184",
      "formula":"D124-D123=C(m,124)-C(m,123)-sum_{r=2}^{121}C(m,r)",
      "delta_366_to_369":values,
      "first_positive_threshold":369,
      "monotonicity":"After division by C(m,123), (m-123)/124 increases and every lower-binomial ratio C(m,r)/C(m,123), r<123, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D124,3*2^(m-2)) for m>=369, conditional on the inherited structural and singleton lemmas.",
      "bound_at_369":universal_bound(369),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":369,"deltas":values,"bound_at_369":result["bound_at_369"]}))
if __name__=="__main__": main()
