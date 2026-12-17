#!/usr/bin/env python3
"""AH.7.243: exact comparison of the 183-set and 182-set deficits."""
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
    return deficit(183, m) - deficit(182, m)


def conditional_bound(m: int) -> int:
    if m < 546:
        raise ValueError("the improved 183-set bound is asserted only for m>=546")
    return max((1 << m) - deficit(183, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(183, 546))
    assert delta(546) > 0
    for m in range(546, 559):
        assert delta(m + 1) * C(m, 182) > delta(m) * C(m + 1, 182)
    return {str(m): delta(m) for m in range(543, 548)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.243",
        "formula": "D183-D182=C(m,183)-C(m,182)-sum_{r=2}^{181}C(m,r)",
        "delta_543_to_547": values,
        "first_positive_threshold": 546,
        "threshold_audit": "delta(m)<0 for every integer 183<=m<=545; delta(546)>0",
        "monotonicity": "After division by C(m,182), (m-182)/183 increases and every lower-binomial ratio C(m,r)/C(m,182), r<182, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,182)>delta(m)*C(m+1,182), checked for m=546,...,558",
        "conditional_bound": "mu <= max(2^m-D183,3*2^(m-2)) for m>=546, conditional on inherited structural and singleton lemmas.",
        "bound_at_546": conditional_bound(546),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 546, "deltas": values, "bound_at_546": result["bound_at_546"]}))


if __name__ == "__main__":
    main()
