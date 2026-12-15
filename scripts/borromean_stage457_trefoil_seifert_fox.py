#!/usr/bin/env python3
"""Stage 457: trefoil Alexander polynomial from Seifert and Fox matrices."""
import json
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
t = sp.symbols("t")


def reduce_word(word):
    out = []
    for ch in word:
        if out and out[-1] == ch.swapcase():
            out.pop()
        else:
            out.append(ch)
    return "".join(out)


def inverse(word):
    return "".join(ch.swapcase() for ch in reversed(word))


def right_fox_abelianized(word):
    """Right Fox derivatives for a,b with both meridians sent to t."""
    result = {"a": sp.Integer(0), "b": sp.Integer(0)}
    for i, ch in enumerate(word):
        suffix = word[i + 1:]
        exponent = sum(1 if letter.islower() else -1 for letter in suffix)
        suffix_image = t ** exponent
        if ch in "ab":
            result[ch] += suffix_image
        else:
            result[ch.lower()] += -t**-1 * suffix_image
    return {g: sp.factor(value) for g, value in result.items()}


def main():
    # A genus-one Seifert surface for the right-handed trefoil, with
    # an oriented basis chosen to give this Seifert matrix.
    V = sp.Matrix([[1, 0], [-1, 1]])
    seifert_det = sp.factor((V - t * V.T).det())
    expected = t**2 - t + 1
    seifert_ok = sp.factor(seifert_det - expected) == 0
    skew_ok = (V - V.T).det() == 1
    normalization_ok = seifert_det.subs(t, 1) == 1
    symmetry_ok = sp.factor(t**2 * seifert_det.subs(t, 1/t) - seifert_det) == 0

    # Wirtinger presentation of the trefoil: <a,b | aba=bab>.
    # Use r = aba (bab)^-1 and the right Fox convention fixed in the diary.
    relator = reduce_word("aba" + inverse("bab"))
    fox = right_fox_abelianized(relator)
    fox_a_expected = expected / t**3
    fox_b_expected = -expected / t**3
    fox_ok = (
        sp.factor(fox["a"] - fox_a_expected) == 0
        and sp.factor(fox["b"] - fox_b_expected) == 0
    )
    fox_gcd = sp.factor(sp.gcd(sp.together(fox["a"] * t**3),
                               sp.together(fox["b"] * t**3)))
    fox_polynomial_ok = sp.factor(fox_gcd - expected) == 0

    # Normalize symmetrically by the Laurent unit t^-1.
    symmetric = sp.factor(seifert_det / t)
    symmetric_form_ok = sp.factor(symmetric - (t - 1 + 1/t)) == 0

    checks = {
        "Seifert_determinant_is_t2_minus_t_plus_1": seifert_ok,
        "Seifert_skew_part_is_unimodular": skew_ok,
        "Alexander_normalization_at_one_is_one": normalization_ok,
        "reciprocity_symmetry": symmetry_ok,
        "right_Fox_derivatives_match_exactly": fox_ok,
        "Fox_gcd_matches_Seifert_polynomial": fox_polynomial_ok,
        "symmetric_Laurent_normalization": symmetric_form_ok,
    }
    assert all(checks.values()), checks

    payload = {
        "stage": 457,
        "status": "verified_trefoil_seifert_and_fox_agree",
        "knot": "right-handed trefoil",
        "seifert_matrix": [[int(V[i, j]) for j in range(2)] for i in range(2)],
        "seifert_polynomial_det_V_minus_t_VT": str(seifert_det),
        "wirtinger_presentation": "<a,b | aba=bab>",
        "relator_word": relator,
        "right_fox_derivatives_after_abelianization": {
            "D_a": str(fox["a"]), "D_b": str(fox["b"])
        },
        "fox_gcd_up_to_units": str(fox_gcd),
        "symmetric_normalization": str(symmetric),
        "checks": checks,
        "limitations": [
            "The matrix is for a chosen oriented genus-one Seifert surface and basis of the trefoil.",
            "The Fox computation uses the stated Wirtinger presentation and right-derivative convention.",
            "Agreement of these two constructions in this example is not a proof of their general equivalence.",
            "No claim of novelty or priority is made."
        ],
        "verifier": "scripts/borromean_stage457_trefoil_seifert_fox.py"
    }
    target = ROOT / "certificados/borromean_stage457_trefoil_seifert_fox.json"
    target.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    for key, passed in checks.items():
        print(f"{key}: {'PASS' if passed else 'FAIL'}")
    print("Stage 457: PASS")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
