#!/usr/bin/env python3
"""AH.7.280: exact comparison of the 220-set and 219-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m: int, k: int) -> int:
    return comb(m,k) if m >= k >= 0 else 0

def deficit(k: int, m: int) -> int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m: int) -> int:
    return deficit(220,m)-deficit(219,m)

def conditional_bound(m: int) -> int:
    if m < 657:
        raise ValueError("the improved 220-set bound is asserted only for m>=657")
    return max((1<<m)-deficit(220,m),3*(1<<(m-2)))

def audit() -> dict[str,int]:
    assert all(delta(m)<0 for m in range(220,657))
    assert delta(657)>0
    for m in range(657,673):
        assert delta(m+1)*C(m,219)>delta(m)*C(m+1,219)
    return {str(m):delta(m) for m in range(654,661)}

def main() -> None:
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    values=audit()
    result={"stage":"AH.7.280","formula":"D220-D219=C(m,220)-C(m,219)-sum_{r=2}^{218}C(m,r)",
      "delta_654_to_660":values,"first_positive_threshold":657,
      "threshold_audit":"delta(m)<0 for every integer 220<=m<=656; delta(657)>0",
      "normalization":"delta(m)/C(m,219)=(m-219)/220-sum_{r=2}^{218} C(m,r)/C(m,219)",
      "monotonicity":"The first term strictly increases and every lower-binomial ratio strictly decreases for m>=657.",
      "monotonicity_cross_multiplication":"delta(m+1)*C(m,219)>delta(m)*C(m+1,219), checked for m=657,...,672",
      "conditional_bound":"mu <= max(2^m-D220,3*2^(m-2)) for m>=657, conditional on inherited structural and singleton lemmas.",
      "delta_at_657":delta(657),"deficit_at_657":deficit(220,657),"bound_at_657":conditional_bound(657),
      "scope":"exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"}
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"threshold":657,"deltas":values,"bound_at_657":result["bound_at_657"]}))
if __name__=="__main__": main()
