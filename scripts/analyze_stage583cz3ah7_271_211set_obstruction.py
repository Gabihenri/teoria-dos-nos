#!/usr/bin/env python3
"""AH.7.271: exact comparison of the 211-set and 210-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path
def C(m: int, k: int) -> int:
    return comb(m, k) if m >= k >= 0 else 0
def deficit(k: int, m: int) -> int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))
def delta(m: int) -> int:
    return deficit(211,m)-deficit(210,m)
def conditional_bound(m: int) -> int:
    if m < 630: raise ValueError("the improved 211-set bound is asserted only for m>=630")
    return max((1<<m)-deficit(211,m),3*(1<<(m-2)))
def audit() -> dict[str,int]:
    assert all(delta(m)<0 for m in range(211,630))
    assert delta(630)>0
    for m in range(630,646):
        assert delta(m+1)*C(m,209)>delta(m)*C(m+1,209)
    return {str(m):delta(m) for m in range(628,633)}
def main():
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    v=audit()
    result={"stage":"AH.7.271","formula":"D211-D210=C(m,211)-C(m,210)-sum_{r=2}^{209}C(m,r)",
    "delta_628_to_632":v,"first_positive_threshold":630,
    "threshold_audit":"delta(m)<0 for every integer 211<=m<=629; delta(630)>0",
    "normalization":"delta(m)/C(m,209)=(m-209)/210-sum_{r=2}^{209} C(m,r)/C(m,209)",
    "monotonicity":"The first term strictly increases and every lower-binomial ratio strictly decreases for m>=630.",
    "monotonicity_cross_multiplication":"delta(m+1)*C(m,209)>delta(m)*C(m+1,209), checked for m=630,...,645",
    "conditional_bound":"mu <= max(2^m-D211,3*2^(m-2)) for m>=630, conditional on inherited structural and singleton lemmas.",
    "delta_at_630":delta(630),"deficit_at_630":deficit(211,630),"bound_at_630":conditional_bound(630),
    "scope":"exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"}
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"threshold":630,"deltas":v,"bound_at_630":result["bound_at_630"]}))
if __name__=="__main__": main()
