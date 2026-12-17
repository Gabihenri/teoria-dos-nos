#!/usr/bin/env python3
"""AH.7.285: exact comparison of the 225-set and 224-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m: int, k: int) -> int:
    return comb(m,k) if m >= k >= 0 else 0

def deficit(k: int, m: int) -> int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m: int) -> int:
    return deficit(225,m)-deficit(224,m)

def conditional_bound(m: int) -> int:
    if m < 672:
        raise ValueError("the improved 225-set bound is asserted only for m>=672")
    return max((1<<m)-deficit(225,m),3*(1<<(m-2)))

def audit() -> dict[str,int]:
    assert all(delta(m)<0 for m in range(225,672))
    assert delta(672)>0
    for m in range(672,688):
        assert delta(m+1)*C(m,224)>delta(m)*C(m+1,224)
    return {str(m):delta(m) for m in range(669,676)}

def main() -> None:
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    values=audit()
    result={"stage":"AH.7.285","formula":"D225-D224=C(m,225)-C(m,224)-sum_{r=2}^{223}C(m,r)",
      "delta_669_to_675":values,"first_positive_threshold":672,
      "threshold_audit":"delta(m)<0 for every integer 225<=m<=671; delta(672)>0",
      "normalization":"delta(m)/C(m,224)=(m-224)/225-sum_{r=2}^{223} C(m,r)/C(m,224)",
      "monotonicity":"The linear term strictly increases and every lower-binomial ratio strictly decreases for m>=225; hence the normalized difference is strictly increasing.",
      "monotonicity_cross_multiplication":"delta(m+1)*C(m,224)>delta(m)*C(m+1,224), checked for m=672,...,687",
      "conditional_bound":"mu <= max(2^m-D225,3*2^(m-2)) for m>=672, conditional on inherited structural and singleton lemmas.",
      "delta_at_672":delta(672),"deficit_at_672":deficit(225,672),"bound_at_672":conditional_bound(672),
      "scope":"exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"}
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"threshold":672,"deltas":values,"bound_at_672":result["bound_at_672"]}))
if __name__=="__main__": main()
