#!/usr/bin/env python3
"""Stage 459: Kauffman bracket, Reidemeister identities, and trefoil Jones polynomial."""
import json
from collections import defaultdict
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
A, q = sp.symbols("A q")
delta = -A**2 - A**-2


def add_poly_dict(left, right, scale=1):
    out = defaultdict(lambda: sp.Integer(0))
    for word, coeff in left.items():
        out[word] += coeff
    for word, coeff in right.items():
        out[word] += scale * coeff
    return {w: sp.expand(c) for w, c in out.items() if sp.expand(c) != 0}


def reduce_tl_word(word):
    """Fully reduce words in TL_3 using the Temperley-Lieb relations."""
    word = tuple(word)
    factor = sp.Integer(1)
    while True:
        reduced = False
        for i in range(len(word) - 1):
            if word[i] == word[i + 1]:
                word = word[:i] + word[i:i+1] + word[i+2:]
                factor *= delta
                reduced = True
                break
        if reduced:
            continue
        for i in range(len(word) - 2):
            triple = word[i:i+3]
            if triple == (1, 2, 1):
                word = word[:i] + (1,) + word[i+3:]
                reduced = True
                break
            if triple == (2, 1, 2):
                word = word[:i] + (2,) + word[i+3:]
                reduced = True
                break
        if not reduced:
            return word, sp.expand(factor)


def multiply_tl(left, right):
    out = defaultdict(lambda: sp.Integer(0))
    for w1, c1 in left.items():
        for w2, c2 in right.items():
            reduced, factor = reduce_tl_word(w1 + w2)
            out[reduced] += c1 * c2 * factor
    return {w: sp.expand(c) for w, c in out.items() if sp.expand(c) != 0}


def scale_tl(poly, scalar):
    return {w: sp.expand(scalar * c) for w, c in poly.items()}


def subtract_tl(left, right):
    return add_poly_dict(left, right, -1)


def crossing(generator, positive=True):
    # g_i = A*1 + A^-1*e_i; inverse crossing is A^-1*1 + A*e_i.
    if positive:
        return {(): A, (generator,): A**-1}
    return {(): A**-1, (generator,): A}


def close_two_strand_tl(poly):
    # Markov/diagrammatic closure: closure(1)=two circles=delta; closure(e1)=one circle=1.
    total = 0
    for word, coeff in poly.items():
        reduced, factor = reduce_tl_word(word)
        if reduced == ():
            total += coeff * factor * delta
        elif reduced == (1,):
            total += coeff * factor
        else:
            raise ValueError(f"Unexpected TL2 basis word: {reduced}")
    return sp.factor(total)


def main():
    # Loop value and local curl factors.
    loop_ok = sp.factor(delta + A**2 + A**-2) == 0
    positive_curl = sp.factor(A * delta + A**-1)
    negative_curl = sp.factor(A**-1 * delta + A)
    curl_pos_ok = sp.factor(positive_curl + A**3) == 0
    curl_neg_ok = sp.factor(negative_curl + A**-3) == 0

    # Reidemeister II: g_i g_i^{-1}=1 in TL2.
    g = crossing(1, True)
    g_inv = crossing(1, False)
    r2_product = multiply_tl(g, g_inv)
    r2_ok = r2_product == {(): sp.Integer(1)}

    # Reidemeister III / braid relation in TL3:
    # g1 g2 g1 = g2 g1 g2, using e_i^2=delta e_i and e1e2e1=e1, e2e1e2=e2.
    g1, g2 = crossing(1, True), crossing(2, True)
    left = multiply_tl(multiply_tl(g1, g2), g1)
    right = multiply_tl(multiply_tl(g2, g1), g2)
    r3_difference = subtract_tl(left, right)
    r3_ok = len(r3_difference) == 0

    # Positive trefoil is closure of sigma_1^3.
    braid = multiply_tl(multiply_tl(g, g), g)
    bracket = close_two_strand_tl(braid)
    expected_bracket = -A**5 - A**-3 + A**-7
    bracket_ok = sp.factor(bracket - expected_bracket) == 0

    writhe = 3
    normalized = sp.factor((-A**3)**(-writhe) * bracket)
    expected_normalized = A**-4 + A**-12 - A**-16
    normalized_ok = sp.factor(normalized - expected_normalized) == 0
    # q=A^-4, hence the Jones polynomial is q + q^3 - q^4.
    jones = sp.expand(normalized.subs(A, q**sp.Rational(-1, 4)))
    jones_ok = sp.factor(jones - (q + q**3 - q**4)) == 0

    # R1 cancellation under writhe normalization for both curl signs.
    r1_pos_ok = sp.factor((-A**3)**-1 * positive_curl - 1) == 0
    r1_neg_ok = sp.factor((-A**3)**1 * negative_curl - 1) == 0

    checks = {
        "loop_value_delta": loop_ok,
        "positive_R1_curl_factor": curl_pos_ok,
        "negative_R1_curl_factor": curl_neg_ok,
        "Reidemeister_II_TL_inverse_identity": r2_ok,
        "Reidemeister_III_TL_braid_identity": r3_ok,
        "positive_trefoil_bracket": bracket_ok,
        "writhe_normalization": normalized_ok,
        "Jones_polynomial_q_plus_q3_minus_q4": jones_ok,
        "positive_R1_normalization_cancellation": r1_pos_ok,
        "negative_R1_normalization_cancellation": r1_neg_ok,
    }
    assert all(checks.values()), checks

    payload = {
        "stage": 459,
        "status": "exact_symbolic_checks_passed",
        "conventions": {
            "bracket_crossing": "A*0_smoothing + A**(-1)*1_smoothing",
            "unknot_bracket": "1",
            "disjoint_circle_factor": "-A**2 - A**(-2)",
            "writhe_normalization": "(-A**3)**(-w)",
            "Jones_variable": "q=A**(-4)"
        },
        "positive_trefoil": {
            "presentation": "closure of the positive 2-braid sigma_1^3",
            "writhe": 3,
            "bracket": str(bracket),
            "normalized_bracket": str(normalized),
            "Jones_polynomial": str(jones)
        },
        "checks": checks,
        "limitations": [
            "The TL algebra verifier checks the local algebraic identities behind Reidemeister II and III, not arbitrary planar diagrams.",
            "The curl identities verify Reidemeister I cancellation under writhe normalization.",
            "The trefoil closure calculation is exact in the two-strand Temperley-Lieb algebra.",
            "No novelty or priority claim is made."
        ],
        "verifier": "scripts/borromean_stage459_kauffman_jones.py"
    }
    target = ROOT / "certificados/borromean_stage459_kauffman_jones.json"
    target.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
    print("Stage 459: PASS")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
