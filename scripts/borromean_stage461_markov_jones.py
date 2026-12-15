#!/usr/bin/env python3
"""Stage 461: exact Markov-move checks for the Jones polynomial of closed braids."""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp

from borromean_stage460_jones_state_sum import (
    A, bracket_closed_braid, jones_closed_braid, writhe
)

ROOT = Path(__file__).resolve().parents[1]


def inverse(word):
    return tuple((i, -sign) for i, sign in reversed(word))


def normalized_bracket(strands, word):
    return sp.factor((-A**3) ** (-writhe(word)) * bracket_closed_braid(strands, word))


def equal(left, right):
    return sp.factor(left - right) == 0


def main():
    checks = {}

    # Braid-group defining relations.
    left_yb = ((0, 1), (1, 1), (0, 1))
    right_yb = ((1, 1), (0, 1), (1, 1))
    checks["yang_baxter_B3_bracket"] = equal(
        bracket_closed_braid(3, left_yb),
        bracket_closed_braid(3, right_yb),
    )
    left_far = ((0, 1), (2, -1), (0, -1))
    right_far = ((2, -1), (0, 1), (0, -1))
    checks["distant_generators_B4_bracket"] = equal(
        bracket_closed_braid(4, left_far),
        bracket_closed_braid(4, right_far),
    )

    # Conjugation invariance: closure bracket and writhe are unchanged.
    beta = ((0, 1), (1, -1), (0, 1), (1, 1))
    gamma = ((1, 1), (0, -1))
    conjugate = gamma + beta + inverse(gamma)
    checks["conjugation_bracket"] = equal(
        bracket_closed_braid(3, beta),
        bracket_closed_braid(3, conjugate),
    )
    checks["conjugation_writhe"] = writhe(beta) == writhe(conjugate)
    checks["conjugation_normalized_Jones"] = equal(
        normalized_bracket(3, beta),
        normalized_bracket(3, conjugate),
    )

    # Markov stabilization: append the new rightmost generator.
    base = ((0, 1), (0, -1), (0, 1), (0, 1))
    base_bracket = bracket_closed_braid(2, base)
    base_writhe = writhe(base)
    for sign, label in ((1, "positive"), (-1, "negative")):
        stabilized = base + ((1, sign),)
        stabilized_bracket = bracket_closed_braid(3, stabilized)
        expected_factor = -A**(3 * sign)
        checks[f"{label}_stabilization_bracket_factor"] = equal(
            stabilized_bracket, expected_factor * base_bracket
        )
        checks[f"{label}_stabilization_writhe"] = (
            writhe(stabilized) == base_writhe + sign
        )
        checks[f"{label}_stabilization_normalized_invariance"] = equal(
            normalized_bracket(3, stabilized),
            normalized_bracket(2, base),
        )

    # Cross-check normalized polynomial output on both sides of Markov moves.
    _, base_jones = jones_closed_braid(2, base)
    _, pos_jones = jones_closed_braid(3, base + ((1, 1),))
    _, neg_jones = jones_closed_braid(3, base + ((1, -1),))
    q = sp.symbols("q")
    checks["positive_stabilization_Jones_output"] = equal(pos_jones, base_jones)
    checks["negative_stabilization_Jones_output"] = equal(neg_jones, base_jones)

    assert all(checks.values()), {k: v for k, v in checks.items() if not v}
    payload = {
        "stage": 461,
        "status": "exact_markov_move_checks_passed",
        "conventions": {
            "delta": "-A^2-A^(-2)",
            "positive_stabilization_bracket_factor": "-A^3",
            "negative_stabilization_bracket_factor": "-A^(-3)",
            "normalization": "(-A^3)^(-writhe) * bracket",
            "Jones_variable": "q=A^(-4)"
        },
        "checks": checks,
        "mathematical_scope": [
            "Braid relations are tested on explicit words; their general validity follows from the Temperley-Lieb representation relations.",
            "Conjugation is tested on an explicit braid; general closure invariance follows from cyclicity of the Markov trace.",
            "Both Markov stabilization signs are checked exactly, including cancellation by writhe normalization.",
            "The full Markov theorem is invoked as a classical theorem, not reproved by this finite test suite."
        ],
        "limitations": [
            "Finite examples are regression tests, not a proof for all braid words.",
            "The proof of arbitrary-word invariance depends on the braid-group representation and Markov trace identities.",
            "No novelty or priority claim is made."
        ],
        "verifier": "scripts/borromean_stage461_markov_jones.py"
    }
    (ROOT / "certificados/borromean_stage461_markov_jones.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
    print(f"Stage 461: {len(checks)} exact checks PASS")


if __name__ == "__main__":
    main()
