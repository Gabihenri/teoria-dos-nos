#!/usr/bin/env python3
"""AH.7.239: exact comparison of the 179-set and 178-set deficits."""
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
    return deficit(179, m) - deficit(178, m)


def conditional_bound(m: int) -> int:
    if m < 534:
        raise ValueError("the improved 179-set bound is asserted only for m>=534")
    return max((1 << m) - deficit(179, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(179, 534))
    assert delta(534) > 0
    for m in range(534, 547):
        assert delta(m + 1) * C(m, 178) > delta(m) * C(m + 1, 178)
    return {str(m): delta(m) for m in range(531, 536)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.239",
        "formula": "D179-D178=C(m,179)-C(m,178)-sum_{r=2}^{177}C(m,r)",
        "delta_531_to_535": values,
        "first_positive_threshold": 534,
        "threshold_audit": "delta(m)<0 for every integer 179<=m<=533; delta(534)>0",
        "monotonicity": "After division by C(m,178), (m-178)/179 increases and every lower-binomial ratio C(m,r)/C(m,178), r<178, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,178)>delta(m)*C(m+1,178), checked for m=534,...,546",
        "conditional_bound": "mu <= max(2^m-D179,3*2^(m-2)) for m>=534, conditional on inherited structural and singleton lemmas.",
        "bound_at_534": conditional_bound(534),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 534, "deltas": values, "bound_at_534": result["bound_at_534"]}))


if __name__ == "__main__":
    main()
