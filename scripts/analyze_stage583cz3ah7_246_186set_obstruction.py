#!/usr/bin/env python3
"""AH.7.246: exact comparison of the 186-set and 185-set deficits."""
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
    return deficit(186, m) - deficit(185, m)


def conditional_bound(m: int) -> int:
    if m < 555:
        raise ValueError("the improved 186-set bound is asserted only for m>=555")
    return max((1 << m) - deficit(186, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(186, 555))
    assert delta(555) > 0
    for m in range(555, 568):
        assert delta(m + 1) * C(m, 185) > delta(m) * C(m + 1, 185)
    return {str(m): delta(m) for m in range(552, 557)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.246",
        "formula": "D186-D185=C(m,186)-C(m,185)-sum_{r=2}^{184}C(m,r)",
        "delta_552_to_556": values,
        "first_positive_threshold": 555,
        "threshold_audit": "delta(m)<0 for every integer 186<=m<=554; delta(555)>0",
        "monotonicity": "After division by C(m,185), (m-185)/186 increases and every lower-binomial ratio C(m,r)/C(m,185), r<185, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,185)>delta(m)*C(m+1,185), checked for m=555,...,567",
        "conditional_bound": "mu <= max(2^m-D186,3*2^(m-2)) for m>=555, conditional on inherited structural and singleton lemmas.",
        "bound_at_555": conditional_bound(555),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 555, "deltas": values, "bound_at_555": result["bound_at_555"]}))


if __name__ == "__main__":
    main()
