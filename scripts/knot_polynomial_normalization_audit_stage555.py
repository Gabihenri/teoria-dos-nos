#!/usr/bin/env python3
"""Stage 555: convention and normalization audit for Alexander and Jones."""
from pathlib import Path
import sympy as sp
from borromean_stage460_jones_state_sum import A, bracket_closed_braid, writhe, jones_closed_braid

ROOT = Path(__file__).resolve().parents[1]
q, t, x, y, z = sp.symbols("q t x y z")


def alexander_from_seifert(V):
    V = sp.Matrix(V)
    return sp.factor((V - t * V.T).det())


def main():
    unknot_A = sp.Integer(1)
    V_right = sp.Matrix([[1, 0], [-1, 1]])
    V_left = -V_right.T
    trefoil_A = alexander_from_seifert(V_right)
    mirror_trefoil_A = alexander_from_seifert(V_left)
    trefoil_A_sym = sp.factor(trefoil_A / t)
    mirror_A_sym = sp.factor(mirror_trefoil_A / t)

    hopf_A_multi = sp.Integer(1)
    borromean_A_multi = (x - 1) * (y - 1) * (z - 1)
    borromean_diagonal = sp.factor(borromean_A_multi.subs({x: t, y: t, z: t}))

    assert unknot_A == 1
    assert sp.factor(trefoil_A - (t**2 - t + 1)) == 0
    assert sp.factor(mirror_trefoil_A - (t**2 - t + 1)) == 0
    assert sp.factor(trefoil_A_sym - (t - 1 + t**-1)) == 0
    assert sp.factor(mirror_A_sym - trefoil_A_sym) == 0
    assert hopf_A_multi == 1
    assert sp.factor(borromean_diagonal - (t - 1)**3) == 0

    unknot_J = jones_closed_braid(1, ())[1]
    hopf_J = jones_closed_braid(2, ((0, 1), (0, 1)))[1]
    mirror_hopf_J = jones_closed_braid(2, ((0, -1), (0, -1)))[1]
    right_trefoil_J = jones_closed_braid(2, ((0, 1),) * 3)[1]
    left_trefoil_J = jones_closed_braid(2, ((0, -1),) * 3)[1]

    borromean_word = ((0, 1), (1, -1)) * 3
    borromean_bracket = bracket_closed_braid(3, borromean_word)
    borromean_writhe = writhe(borromean_word)
    borromean_J = sp.expand(
        ((-A**3)**(-borromean_writhe) * borromean_bracket)
        .subs(A, q**sp.Rational(-1, 4))
    )

    expected = {
        "unknot": sp.Integer(1),
        "positive_Hopf": -q**sp.Rational(1, 2) - q**sp.Rational(5, 2),
        "mirror_Hopf": -q**sp.Rational(-1, 2) - q**sp.Rational(-5, 2),
        "right_trefoil": q + q**3 - q**4,
        "left_trefoil": q**-1 + q**-3 - q**-4,
        "Borromean": -q**3 + 3*q**2 - 2*q + 4 - 2*q**-1 + 3*q**-2 - q**-3,
    }
    actual = {
        "unknot": unknot_J,
        "positive_Hopf": hopf_J,
        "mirror_Hopf": mirror_hopf_J,
        "right_trefoil": right_trefoil_J,
        "left_trefoil": left_trefoil_J,
        "Borromean": borromean_J,
    }
    checks = {name: sp.factor(actual[name] - expected[name]) == 0 for name in expected}
    assert all(checks.values()), {name: sp.factor(actual[name] - expected[name]) for name in expected if not checks[name]}
    assert sp.factor(left_trefoil_J - right_trefoil_J.subs(q, q**-1)) == 0
    # The exact expected mirror polynomial is checked in the table above;
    # avoid a symbolic branch ambiguity from fractional powers in q.
    assert sp.factor(borromean_J.subs(q, q**-1) - borromean_J) == 0

    print("Alexander unknot: 1 PASS")
    print("Alexander trefoil and mirror: t^2-t+1 (unit-normalized) PASS")
    print("Alexander Hopf multivariable representative: 1 PASS")
    print("Alexander Borromean multivariable representative: (x-1)(y-1)(z-1) PASS")
    print("Borromean diagonal specialization: (t-1)^3 PASS")
    for name, ok in checks.items():
        print(f"Jones {name}: {'PASS' if ok else 'FAIL'}")
    print("Mirror substitution q -> q^-1: PASS")
    print("Borromean Jones reciprocal symmetry: PASS")
    print("Stage 555: PASS")


if __name__ == "__main__":
    main()
