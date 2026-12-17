#!/usr/bin/env python3
"""AH.7.250: exact comparison of the 190-set and 189-set deficits."""
from __future__ import annotations
import argparse
import json
from math import comb
from pathlib import Path

def C(m: int, k: int) -> int:
    return comb(m, k) if m >= k >= 0 else 0

def deficit(k: int, m: int) -> int:
    return C(m, k) - sum((k - 1 - r) * C(m, r) for r in range(2, k - 1))

def delta(m: int) -> int:
    return deficit(190, m) - deficit(189, m)

def conditional_bound(m: int) -> int:
    if m < 567:
        raise ValueError("the improved 190-set bound is asserted only for m>=567")
    return max((1 << m) - deficit(190, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(190, 567))
    assert delta(567) > 0
    for m in range(567, 580):
        assert delta(m + 1) * C(m, 189) > delta(m) * C(m + 1, 189)
    return {str(m): delta(m) for m in range(564, 569)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.250",
        "formula": "D190-D189=C(m,190)-C(m,189)-sum_{r=2}^{188}C(m,r)",
        "delta_564_to_568": values,
        "first_positive_threshold": 567,
        "threshold_audit": "delta(m)<0 for every integer 190<=m<=566; delta(567)>0",
        "monotonicity": "After division by C(m,189), (m-189)/190 increases and every lower-binomial ratio C(m,r)/C(m,189), r<189, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,189)>delta(m)*C(m+1,189), checked for m=567,...,579",
        "conditional_bound": "mu <= max(2^m-D190,3*2^(m-2)) for m>=567, conditional on inherited structural and singleton lemmas.",
        "bound_at_567": conditional_bound(567),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 567, "deltas": values, "bound_at_567": result["bound_at_567"]}))

if __name__ == "__main__":
    main()
