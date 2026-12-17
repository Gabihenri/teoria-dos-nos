#!/usr/bin/env python3
"""AH.7.191: exact comparison of the 131-set and 130-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(131,m)-deficit(130,m)

def universal_bound(m:int)->int:
    if m<390:
        raise ValueError("the improved 131-set bound is asserted only for m>=390")
    return max((1<<m)-deficit(131,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(387,391)}
    assert all(values[str(m)]<0 for m in (387,388,389))
    assert values["390"]>0
    # Normalize by C(m,130): C(m,131)/C(m,130)=(m-130)/131.
    # For r<130, C(m,r)/C(m,130) decreases with m.
    for m in range(390,403):
        assert delta(m+1)*C(m,130)>delta(m)*C(m+1,130)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.191",
      "formula":"D131-D130=C(m,131)-C(m,130)-sum_{r=2}^{128}C(m,r)",
      "delta_387_to_390":values,
      "first_positive_threshold":390,
      "monotonicity":"After division by C(m,130), (m-130)/131 increases and every lower-binomial ratio C(m,r)/C(m,130), r<130, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D131,3*2^(m-2)) for m>=390, conditional on the inherited structural and singleton lemmas.",
      "bound_at_390":universal_bound(390),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"threshold":390,"deltas":values,"bound_at_390":result["bound_at_390"]}))
if __name__=="__main__": main()
