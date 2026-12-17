#!/usr/bin/env python3
"""AH.7.283: exact comparison of the 223-set and 222-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m: int, k: int) -> int:
    return comb(m,k) if m >= k >= 0 else 0

def deficit(k: int, m: int) -> int:
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(m: int) -> int:
    return deficit(223,m)-deficit(222,m)

def conditional_bound(m: int) -> int:
    if m < 666:
        raise ValueError("the improved 223-set bound is asserted only for m>=666")
    return max((1<<m)-deficit(223,m),3*(1<<(m-2)))

def audit() -> dict[str,int]:
    assert all(delta(m)<0 for m in range(223,666))
    assert delta(666)>0
    for m in range(666,682):
        assert delta(m+1)*C(m,222)>delta(m)*C(m+1,222)
    return {str(m):delta(m) for m in range(663,670)}

def main() -> None:
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    values=audit()
    result={"stage":"AH.7.283","formula":"D223-D222=C(m,223)-C(m,222)-sum_{r=2}^{221}C(m,r)",
      "delta_663_to_669":values,"first_positive_threshold":666,
      "threshold_audit":"delta(m)<0 for every integer 223<=m<=665; delta(666)>0",
      "normalization":"delta(m)/C(m,222)=(m-222)/223-sum_{r=2}^{221} C(m,r)/C(m,222)",
      "monotonicity":"The first term strictly increases and every lower-binomial ratio strictly decreases for m>=666.",
      "monotonicity_cross_multiplication":"delta(m+1)*C(m,222)>delta(m)*C(m+1,222), checked for m=666,...,681",
      "conditional_bound":"mu <= max(2^m-D223,3*2^(m-2)) for m>=666, conditional on inherited structural and singleton lemmas.",
      "delta_at_666":delta(666),"deficit_at_666":deficit(223,666),"bound_at_666":conditional_bound(666),
      "scope":"exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"}
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2)+"\\n",encoding="utf-8")
    print(json.dumps({"threshold":666,"deltas":values,"bound_at_666":result["bound_at_666"]}))
if __name__=="__main__": main()
