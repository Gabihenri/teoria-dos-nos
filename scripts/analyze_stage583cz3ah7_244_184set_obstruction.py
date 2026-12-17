#!/usr/bin/env python3
"""AH.7.244: exact comparison of the 184-set and 183-set deficits."""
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
    return deficit(184, m) - deficit(183, m)


def conditional_bound(m: int) -> int:
    if m < 549:
        raise ValueError("the improved 184-set bound is asserted only for m>=549")
    return max((1 << m) - deficit(184, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(184, 549))
    assert delta(549) > 0
    for m in range(549, 562):
        assert delta(m + 1) * C(m, 183) > delta(m) * C(m + 1, 183)
    return {str(m): delta(m) for m in range(546, 551)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.244",
        "formula": "D184-D183=C(m,184)-C(m,183)-sum_{r=2}^{182}C(m,r)",
        "delta_546_to_550": values,
        "first_positive_threshold": 549,
        "threshold_audit": "delta(m)<0 for every integer 184<=m<=548; delta(549)>0",
        "monotonicity": "After division by C(m,183), (m-183)/184 increases and every lower-binomial ratio C(m,r)/C(m,183), r<183, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,183)>delta(m)*C(m+1,183), checked for m=549,...,561",
        "conditional_bound": "mu <= max(2^m-D184,3*2^(m-2)) for m>=549, conditional on inherited structural and singleton lemmas.",
        "bound_at_549": conditional_bound(549),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 549, "deltas": values, "bound_at_549": result["bound_at_549"]}))


if __name__ == "__main__":
    main()
