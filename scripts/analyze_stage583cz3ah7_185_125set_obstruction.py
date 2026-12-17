#!/usr/bin/env python3
"""AH.7.185: exact comparison of the 125-set and 124-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(125,m)-deficit(124,m)

def universal_bound(m:int)->int:
    if m<372:
        raise ValueError("the improved 125-set bound is asserted only for m>=372")
    return max((1<<m)-deficit(125,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(369,373)}
    assert all(values[str(m)]<0 for m in (369,370,371))
    assert values["372"]>0
    # Normalize by C(m,124): C(m,125)/C(m,124)=(m-124)/125.
    # For r<124, C(m,r)/C(m,124) decreases with m.
    for m in range(372,385):
        assert delta(m+1)*C(m,124)>delta(m)*C(m+1,124)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.185",
      "formula":"D125-D124=C(m,125)-C(m,124)-sum_{r=2}^{122}C(m,r)",
      "delta_369_to_372":values,
      "first_positive_threshold":372,
      "monotonicity":"After division by C(m,124), (m-124)/125 increases and every lower-binomial ratio C(m,r)/C(m,124), r<124, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D125,3*2^(m-2)) for m>=372, conditional on the inherited structural and singleton lemmas.",
      "bound_at_372":universal_bound(372),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":372,"deltas":values,"bound_at_372":result["bound_at_372"]}))
if __name__=="__main__": main()
