#!/usr/bin/env python3
"""Stage 455: multivariable Alexander polynomial from right Fox derivatives.

Uses the Borromean presentation already fixed in the repository:
G=<a,b,c | [a,[c,b^-1]], [b,[a,c^-1]]>.
The abelianized Fox matrix is evaluated in Z[a^±1,b^±1,c^±1].
SymPy is used only for exact Laurent-polynomial factorization/gcd.
"""
from collections import defaultdict
import json
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
a, b, c = sp.symbols("a b c")


def reduce_word(word):
    out = []
    for ch in word:
        if out and out[-1] == ch.swapcase():
            out.pop()
        else:
            out.append(ch)
    return tuple(out)


def mul(*words):
    return reduce_word(tuple(ch for word in words for ch in word))


def inv(word):
    return tuple(ch.swapcase() for ch in reversed(word))


def comm(u, v):
    return mul(u, v, inv(u), inv(v))


def fox(word):
    deriv = {g: defaultdict(int) for g in "abc"}
    for i, ch in enumerate(word):
        suffix = word[i + 1:]
        if ch in "abc":
            deriv[ch][suffix] += 1
        else:
            deriv[ch.lower()][mul((ch,), suffix)] -= 1
    return deriv


def abelian_exponents(word):
    exponents = [0, 0, 0]
    for ch in word:
        idx = "abc".index(ch.lower())
        exponents[idx] += 1 if ch.islower() else -1
    return tuple(exponents)


def abelianize(poly):
    terms = defaultdict(int)
    for word, coefficient in poly.items():
        terms[abelian_exponents(word)] += coefficient
    return {
        exponent: coefficient
        for exponent, coefficient in terms.items()
        if coefficient
    }


def to_expr(poly):
    return sp.expand(sum(
        coefficient * a**exponent[0] * b**exponent[1] * c**exponent[2]
        for exponent, coefficient in poly.items()
    ))


def unit_normalize_laurent(expr):
    """Remove only a Laurent monomial unit, not a nonunit polynomial factor."""
    expr = sp.factor(expr)
    numerator, denominator = sp.fraction(expr)
    # Convert Laurent rational expression to a polynomial by clearing
    # negative exponents; the removed monomial is a unit in the Laurent ring.
    together = sp.cancel(numerator / denominator)
    together = sp.factor(together)
    return together


def main():
    A, B, C = "A", "B", "C"
    r = comm(("a",), comm(("c",), (B,)))
    s = comm(("b",), comm(("a",), (C,)))
    derivs = [fox(r), fox(s)]

    # Rows are relators; columns are a,b,c. Right-Fox convention as in Stage 218.
    matrix = sp.Matrix([
        [to_expr(abelianize(derivs[i][g])) for g in "abc"]
        for i in range(2)
    ])
    expected = sp.Matrix([
        [0, (a-1)*(c-1)/(a*c),
         -(b-1)*(c-1)/(a*c)],
        [(b-1)*(c-1)/(a*b), 0,
         -(a-1)*(b-1)/(a*b)],
    ])
    # Exact matrix equality after the fixed word/abelianization convention.
    # The entries are allowed Laurent monomial units; verify by direct factorization.
    entry_checks = []
    for i in range(2):
        for j in range(3):
            difference = sp.factor(matrix[i, j] - expected[i, j])
            entry_checks.append(difference == 0)
    assert all(entry_checks), (matrix, expected)

    minors = []
    for cols in ((0, 1), (0, 2), (1, 2)):
        minors.append(sp.factor(matrix[:, cols].det()))

    expected_minors = [
        (a-1)*(b-1)*(c-1)**2/(a**2*b*c),
        -(a-1)*(b-1)**2*(c-1)/(a**2*b*c),
        (a-1)**2*(b-1)*(c-1)/(a**2*b*c),
    ]
    minor_checks = [
        sp.factor(minors[i] - expected_minors[i]) == 0
        for i in range(3)
    ]
    assert all(minor_checks), (minors, expected_minors)

    # GCD in the Laurent polynomial ring, up to units ±a^i b^j c^k.
    polynomial_minors = [
        sp.Poly(sp.cancel(m * a**2*b*c), a, b, c)
        for m in minors
    ]
    gcd_poly = polynomial_minors[0].gcd(polynomial_minors[1]).gcd(
        polynomial_minors[2]
    ).as_expr()
    gcd_factor = sp.factor(gcd_poly)
    expected_gcd = (a-1)*(b-1)*(c-1)
    gcd_ok = sp.factor(gcd_factor / expected_gcd) == 1
    assert gcd_ok, gcd_factor

    # The multivariable polynomial specializes to (t-1)^3 on the diagonal.
    t = sp.symbols("t")
    diagonal = sp.factor(expected_gcd.subs({a: t, b: t, c: t}))
    assert diagonal == (t-1)**3

    # Unknot normalization: empty Seifert matrix has determinant 1.
    unknot_det = sp.det(sp.zeros(0, 0))
    assert unknot_det == 1

    checks = {
        "abelianized_Fox_matrix_exact": all(entry_checks),
        "three_maximal_minors_exact": all(minor_checks),
        "Laurent_gcd_is_product_of_three_variable_factors": gcd_ok,
        "diagonal_specialization_is_t_minus_one_cubed": diagonal == (t-1)**3,
        "empty_Seifert_matrix_gives_unknot_polynomial_one": unknot_det == 1,
    }
    assert all(checks.values()), checks

    payload = {
        "stage": 455,
        "status": "verified_exact_multivariable_alexander_calculation",
        "presentation": {
            "generators": ["a", "b", "c"],
            "relators": ["[a,[c,b^-1]]", "[b,[a,c^-1]]"],
            "commutator": "[u,v]=u v u^-1 v^-1",
            "fox_convention": "w-1=sum_g (g-1)D_g(w); D_g(uv)=D_g(u)v+D_g(v)",
            "abelianization": {"a": "x", "b": "y", "c": "z"},
        },
        "abelianized_right_fox_matrix": [
            [str(matrix[i, j]) for j in range(3)] for i in range(2)
        ],
        "maximal_minors": [str(m) for m in minors],
        "gcd_up_to_laurent_units": str(expected_gcd),
        "multivariable_alexander_polynomial": "(x-1)(y-1)(z-1)",
        "diagonal_specialization": "(t-1)^3",
        "unknot": {
            "empty_Seifert_matrix_determinant": 1,
            "normalized_Alexander_polynomial": "1",
        },
        "checks": checks,
        "limitations": [
            "The polynomial is specified up to multiplication by a Laurent monomial unit ±x^i y^j z^k; the displayed expression is a chosen normalization.",
            "This computes the classical multivariable Alexander polynomial via the gcd of maximal minors of the abelianized Fox matrix for the fixed presentation.",
            "The diagonal one-variable specialization is reported as a specialization of this normalization; alternative one-variable link conventions may divide by standard factors.",
            "The script verifies this presentation and calculation, not a general algorithm for arbitrary link diagrams or a proof that the presentation is a link group."
        ],
        "verifier": "scripts/borromean_stage455_alexander_polynomial.py",
    }
    out = ROOT / "certificados/borromean_stage455_alexander_polynomial.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False,
                              sort_keys=True) + "\n")
    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
    print("Stage 455: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
    print("CERTIFICATE_JSON_END")


if __name__ == "__main__":
    main()
