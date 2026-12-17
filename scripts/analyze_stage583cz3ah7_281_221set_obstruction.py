#!/usr/bin/env python3
"""AH.7.281: exact comparison of the 221-set and 220-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m: int, k: int) -> int:
    return comb(m,k) if m >= k >= 0 else 0

def deficit(k: int, m: int) -> int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m: int) -> int:
    return deficit(221,m)-deficit(220,m)

def conditional_bound(m: int) -> int:
    if m < 660:
        raise ValueError("the improved 221-set bound is asserted only for m>=660")
    return max((1<<m)-deficit(221,m),3*(1<<(m-2)))

def audit() -> dict[str,int]:
    assert all(delta(m)<0 for m in range(221,660))
    assert delta(660)>0
    for m in range(660,676):
        assert delta(m+1)*C(m,220)>delta(m)*C(m+1,220)
    return {str(m):delta(m) for m in range(657,664)}

def main() -> None:
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    values=audit()
    result={"stage":"AH.7.281","formula":"D221-D220=C(m,221)-C(m,220)-sum_{r=2}^{219}C(m,r)",
      "delta_657_to_663":values,"first_positive_threshold":660,
      "threshold_audit":"delta(m)<0 for every integer 221<=m<=659; delta(660)>0",
      "normalization":"delta(m)/C(m,220)=(m-220)/221-sum_{r=2}^{219} C(m,r)/C(m,220)",
      "monotonicity":"The first term strictly increases and every lower-binomial ratio strictly decreases for m>=660.",
      "monotonicity_cross_multiplication":"delta(m+1)*C(m,220)>delta(m)*C(m+1,220), checked for m=660,...,675",
      "conditional_bound":"mu <= max(2^m-D221,3*2^(m-2)) for m>=660, conditional on inherited structural and singleton lemmas.",
      "delta_at_660":delta(660),"deficit_at_660":deficit(221,660),"bound_at_660":conditional_bound(660),
      "scope":"exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"}
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"threshold":660,"deltas":values,"bound_at_660":result["bound_at_660"]}))
if __name__=="__main__": main()
