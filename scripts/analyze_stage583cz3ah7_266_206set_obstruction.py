#!/usr/bin/env python3
"""AH.7.266: exact comparison of the 206-set and 205-set deficits."""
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
    return deficit(206, m) - deficit(205, m)


def conditional_bound(m: int) -> int:
    if m < 615:
        raise ValueError("the improved 206-set bound is asserted only for m>=615")
    return max((1 << m) - deficit(206, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(206, 615))
    assert delta(615) > 0
    for m in range(615, 631):
        assert delta(m + 1) * C(m, 205) > delta(m) * C(m + 1, 205)
    return {str(m): delta(m) for m in range(613, 618)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.266",
        "formula": "D206-D205=C(m,206)-C(m,205)-sum_{r=2}^{204}C(m,r)",
        "delta_613_to_617": values,
        "first_positive_threshold": 615,
        "threshold_audit": "delta(m)<0 for every integer 206<=m<=614; delta(615)>0",
        "normalization": "delta(m)/C(m,205)=(m-205)/206-sum_{r=2}^{204} C(m,r)/C(m,205)",
        "monotonicity": "The first term strictly increases; each lower-binomial ratio strictly decreases for m>=615.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,205)>delta(m)*C(m+1,205), checked for m=615,...,630",
        "conditional_bound": "mu <= max(2^m-D206,3*2^(m-2)) for m>=615, conditional on inherited structural and singleton lemmas.",
        "delta_at_615": delta(615),
        "deficit_at_615": deficit(206, 615),
        "bound_at_615": conditional_bound(615),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 615, "deltas": values, "bound_at_615": result["bound_at_615"]}))


if __name__ == "__main__":
    main()
