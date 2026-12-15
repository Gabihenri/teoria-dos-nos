#!/usr/bin/env python3
"""Stage 462: exact Jones skein-relation checks from closed-braid state sums."""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp

from borromean_stage460_jones_state_sum import jones_closed_braid

ROOT = Path(__file__).resolve().parents[1]
q = sp.symbols("q")


def jones(strands, word):
    return jones_closed_braid(strands, word)[1]


def zero(expr):
    return sp.factor(expr) == 0


def skein_residual(v_plus, v_minus, v_zero):
    # Convention q=A^(-4), V_unknot=1:
    # q^(-1)V(L+) - q V(L-) = (q^(1/2)-q^(-1/2))V(L0).
    return sp.factor(
        q**-1 * v_plus - q * v_minus
        - (q**sp.Rational(1, 2) - q**sp.Rational(-1, 2)) * v_zero
    )


def main():
    # Trefoil crossing change: sigma_1^3 -> sigma_1; oriented smoothing -> sigma_1^2.
    trefoil_plus = jones(2, ((0, 1),) * 3)
    unknot_minus = jones(2, ((0, 1), (0, 1), (0, -1)))
    hopf_smoothing = jones(2, ((0, 1), (0, 1)))

    # Positive Hopf crossing change: sigma_1^2 -> identity on two strands;
    # oriented smoothing gives the closure of sigma_1 (one-component unknot).
    hopf_plus = jones(2, ((0, 1), (0, 1)))
    two_component_unlink = jones(2, ())
    unknot_smoothing = jones(2, ((0, 1),))

    # Mirror trefoil triple gives the mirror relation with all crossing signs reversed.
    trefoil_minus = jones(2, ((0, -1),) * 3)
    unknot_plus_mirror = jones(2, ((0, -1), (0, -1), (0, 1)))
    hopf_smoothing_mirror = jones(2, ((0, -1), (0, -1)))

    checks = {
        "trefoil_plus_expected": zero(trefoil_plus - (q + q**3 - q**4)),
        "crossing_changed_trefoil_is_unknot": zero(unknot_minus - 1),
        "trefoil_smoothing_is_positive_hopf": zero(
            hopf_smoothing - (-q**sp.Rational(1, 2) - q**sp.Rational(5, 2))
        ),
        "trefoil_skein_relation": zero(
            skein_residual(trefoil_plus, unknot_minus, hopf_smoothing)
        ),
        "positive_hopf_expected": zero(
            hopf_plus - (-q**sp.Rational(1, 2) - q**sp.Rational(5, 2))
        ),
        "two_component_unlink_expected": zero(
            two_component_unlink + q**sp.Rational(1, 2) + q**sp.Rational(-1, 2)
        ),
        "hopf_smoothing_is_unknot": zero(unknot_smoothing - 1),
        "hopf_skein_relation": zero(
            skein_residual(hopf_plus, two_component_unlink, unknot_smoothing)
        ),
        "mirror_trefoil_expected": zero(
            trefoil_minus - (q**-1 + q**-3 - q**-4)
        ),
        "mirror_crossing_changed_is_unknot": zero(unknot_plus_mirror - 1),
        "mirror_trefoil_skein_relation": zero(
            skein_residual(
                unknot_plus_mirror, trefoil_minus, hopf_smoothing_mirror
            )
        ),
        "mirror_skein_matches_q_inversion": zero(
            trefoil_minus - trefoil_plus.subs(q, q**-1)
        ),
    }
    assert all(checks.values()), {k: v for k, v in checks.items() if not v}

    payload = {
        "stage": 462,
        "status": "exact_skein_checks_passed",
        "convention": {
            "Jones_variable": "q=A^(-4)",
            "unknot": "1",
            "skein_relation": "q^(-1)V(L+) - q V(L-) = (q^(1/2)-q^(-1/2)) V(L0)",
            "L0": "oriented smoothing"
        },
        "triples": {
            "trefoil": {
                "L_plus": str(trefoil_plus),
                "L_minus": str(unknot_minus),
                "L_zero": str(hopf_smoothing)
            },
            "positive_Hopf": {
                "L_plus": str(hopf_plus),
                "L_minus": str(two_component_unlink),
                "L_zero": str(unknot_smoothing)
            },
            "mirror_trefoil": {
                "L_plus": str(trefoil_minus),
                "L_minus": str(unknot_plus_mirror),
                "L_zero": str(hopf_smoothing_mirror)
            }
        },
        "checks": checks,
        "mathematical_scope": [
            "The skein identity is derived algebraically from the two bracket smoothings and writhe normalization.",
            "The braid examples are exact regression tests using the Stage 460 state-sum engine.",
            "The finite tests do not establish the skein relation for arbitrary diagrams; the local bracket derivation does."
        ],
        "limitations": [
            "The verifier accepts braid closures and selected crossing-change/smoothing triples, not arbitrary planar diagrams.",
            "Half-integer powers are represented symbolically in q.",
            "No novelty or priority claim is made."
        ],
        "verifier": "scripts/borromean_stage462_jones_skein.py"
    }
    (ROOT / "certificados/borromean_stage462_jones_skein.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
    print(f"Stage 462: {len(checks)} exact checks PASS")


if __name__ == "__main__":
    main()
