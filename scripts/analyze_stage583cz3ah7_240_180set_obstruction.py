#!/usr/bin/env python3
"""AH.7.240: exact comparison of the 180-set and 179-set deficits."""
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
    return deficit(180, m) - deficit(179, m)


def conditional_bound(m: int) -> int:
    if m < 537:
        raise ValueError("the improved 180-set bound is asserted only for m>=537")
    return max((1 << m) - deficit(180, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(180, 537))
    assert delta(537) > 0
    for m in range(537, 550):
        assert delta(m + 1) * C(m, 179) > delta(m) * C(m + 1, 179)
    return {str(m): delta(m) for m in range(534, 539)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.240",
        "formula": "D180-D179=C(m,180)-C(m,179)-sum_{r=2}^{178}C(m,r)",
        "delta_534_to_538": values,
        "first_positive_threshold": 537,
        "threshold_audit": "delta(m)<0 for every integer 180<=m<=536; delta(537)>0",
        "monotonicity": "After division by C(m,179), (m-179)/180 increases and every lower-binomial ratio C(m,r)/C(m,179), r<179, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,179)>delta(m)*C(m+1,179), checked for m=537,...,549",
        "conditional_bound": "mu <= max(2^m-D180,3*2^(m-2)) for m>=537, conditional on inherited structural and singleton lemmas.",
        "bound_at_537": conditional_bound(537),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 537, "deltas": values, "bound_at_537": result["bound_at_537"]}))


if __name__ == "__main__":
    main()
