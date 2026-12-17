#!/usr/bin/env python3
"""AH.7.227: exact comparison of the 167-set and 166-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,k:int)->int:
    return comb(m,k) if m>=k>=0 else 0

def deficit(k:int,m:int)->int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m:int)->int:
    return deficit(167,m)-deficit(166,m)

def universal_bound(m:int)->int:
    if m<498:
        raise ValueError("the improved 167-set bound is asserted only for m>=498")
    return max((1<<m)-deficit(167,m),3*(1<<(m-2)))

def audit():
    values={str(m):delta(m) for m in range(495,502)}
    assert all(values[str(m)]<0 for m in (495,496,497))
    assert values["498"]>0
    for m in range(498,511):
        assert delta(m+1)*C(m,166)>delta(m)*C(m+1,166)
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    values=audit()
    result={
      "stage":"AH.7.227",
      "formula":"D167-D166=C(m,167)-C(m,166)-sum_{r=2}^{165}C(m,r)",
      "delta_495_to_501":values,
      "first_positive_threshold":498,
      "monotonicity":"After division by C(m,166), (m-166)/167 increases and every lower-binomial ratio C(m,r)/C(m,166), r<166, strictly decreases.",
      "universal_bound":"mu <= max(2^m-D167,3*2^(m-2)) for m>=498, conditional on inherited structural and singleton lemmas.",
      "bound_at_498":universal_bound(498),
      "scope":"exact integer arithmetic and threshold comparison only; no sharpness, optimality, or novelty claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"threshold":498,"deltas":values,"bound_at_498":result["bound_at_498"]}))
if __name__=="__main__": main()
