#!/usr/bin/env python3
"""AH.7.284: exact comparison of the 224-set and 223-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m: int, k: int) -> int:
    return comb(m,k) if m >= k >= 0 else 0

def deficit(k: int, m: int) -> int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m: int) -> int:
    return deficit(224,m)-deficit(223,m)

def conditional_bound(m: int) -> int:
    if m < 669:
        raise ValueError("the improved 224-set bound is asserted only for m>=669")
    return max((1<<m)-deficit(224,m),3*(1<<(m-2)))

def audit() -> dict[str,int]:
    assert all(delta(m)<0 for m in range(224,669))
    assert delta(669)>0
    for m in range(669,685):
        assert delta(m+1)*C(m,223)>delta(m)*C(m+1,223)
    return {str(m):delta(m) for m in range(666,673)}

def main() -> None:
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    values=audit()
    result={"stage":"AH.7.284","formula":"D224-D223=C(m,224)-C(m,223)-sum_{r=2}^{222}C(m,r)",
      "delta_666_to_672":values,"first_positive_threshold":669,
      "threshold_audit":"delta(m)<0 for every integer 224<=m<=668; delta(669)>0",
      "normalization":"delta(m)/C(m,223)=(m-223)/224-sum_{r=2}^{222} C(m,r)/C(m,223)",
      "monotonicity":"The first term strictly increases and every lower-binomial ratio strictly decreases for m>=669.",
      "monotonicity_cross_multiplication":"delta(m+1)*C(m,223)>delta(m)*C(m+1,223), checked for m=669,...,684",
      "conditional_bound":"mu <= max(2^m-D224,3*2^(m-2)) for m>=669, conditional on inherited structural and singleton lemmas.",
      "delta_at_669":delta(669),"deficit_at_669":deficit(224,669),"bound_at_669":conditional_bound(669),
      "scope":"exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"}
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"threshold":669,"deltas":values,"bound_at_669":result["bound_at_669"]}))
if __name__=="__main__": main()
