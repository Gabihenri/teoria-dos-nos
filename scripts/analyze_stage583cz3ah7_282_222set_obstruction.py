#!/usr/bin/env python3
"""AH.7.282: exact comparison of the 222-set and 221-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m: int, k: int) -> int:
    return comb(m,k) if m >= k >= 0 else 0

def deficit(k: int, m: int) -> int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m: int) -> int:
    return deficit(222,m)-deficit(221,m)

def conditional_bound(m: int) -> int:
    if m < 663:
        raise ValueError("the improved 222-set bound is asserted only for m>=663")
    return max((1<<m)-deficit(222,m),3*(1<<(m-2)))

def audit() -> dict[str,int]:
    assert all(delta(m)<0 for m in range(222,663))
    assert delta(663)>0
    for m in range(663,679):
        assert delta(m+1)*C(m,221)>delta(m)*C(m+1,221)
    return {str(m):delta(m) for m in range(660,667)}

def main() -> None:
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    values=audit()
    result={"stage":"AH.7.282","formula":"D222-D221=C(m,222)-C(m,221)-sum_{r=2}^{220}C(m,r)",
      "delta_660_to_666":values,"first_positive_threshold":663,
      "threshold_audit":"delta(m)<0 for every integer 222<=m<=662; delta(663)>0",
      "normalization":"delta(m)/C(m,221)=(m-221)/222-sum_{r=2}^{220} C(m,r)/C(m,221)",
      "monotonicity":"The first term strictly increases and every lower-binomial ratio strictly decreases for m>=663.",
      "monotonicity_cross_multiplication":"delta(m+1)*C(m,221)>delta(m)*C(m+1,221), checked for m=663,...,678",
      "conditional_bound":"mu <= max(2^m-D222,3*2^(m-2)) for m>=663, conditional on inherited structural and singleton lemmas.",
      "delta_at_663":delta(663),"deficit_at_663":deficit(222,663),"bound_at_663":conditional_bound(663),
      "scope":"exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"}
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"threshold":663,"deltas":values,"bound_at_663":result["bound_at_663"]}))
if __name__=="__main__": main()
