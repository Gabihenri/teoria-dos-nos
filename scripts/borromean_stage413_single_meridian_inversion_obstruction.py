#!/usr/bin/env python3
"""Stage 413: finite-quotient obstruction to a single-meridian inversion.

For each i, find a representation of the Borromean Wirtinger presentation
into SL(2,F_3) for which inverting only m_i (and fixing the other meridians)
breaks at least one defining relator. This proves that this particular
free-group Nielsen inversion does not descend to an endomorphism.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUTPUT = ROOT / "certificados/borromean_stage413_single_meridian_inversion_obstruction.json"
P = 3
I = (1, 0, 0, 1)


def norm(a):
    return tuple(x % P for x in a)


def mul(a, b):
    return norm((
        a[0]*b[0] + a[1]*b[2],
        a[0]*b[1] + a[1]*b[3],
        a[2]*b[0] + a[3]*b[2],
        a[2]*b[1] + a[3]*b[3],
    ))


def inv(a):
    # Every matrix used here has determinant 1.
    return norm((a[3], -a[1], -a[2], a[0]))


def determinant(a):
    return (a[0]*a[3] - a[1]*a[2]) % P


def evaluate(word, generators):
    value = I
    for index, exponent in word:
        value = mul(value, generators[index] if exponent == 1 else inv(generators[index]))
    return value


def main():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    assert source["stage"] == 329
    labels = {"m1": 0, "m2": 1, "m3": 2}
    relators = [
        [(labels[name], int(exponent)) for name, exponent in word]
        for word in source["target_presentation"]["relators"].values()
    ]
    assert len(relators) == 3

    group = [
        (a, b, c, d)
        for a in range(P) for b in range(P)
        for c in range(P) for d in range(P)
        if determinant((a, b, c, d)) == 1
    ]
    assert len(group) == 24

    witnesses = [None, None, None]
    for g1 in group:
        for g2 in group:
            for g3 in group:
                generators = (g1, g2, g3)
                original_images = [evaluate(r, generators) for r in relators]
                if any(value != I for value in original_images):
                    continue
                for flipped in range(3):
                    if witnesses[flipped] is not None:
                        continue
                    changed = list(generators)
                    changed[flipped] = inv(changed[flipped])
                    changed = tuple(changed)
                    changed_images = [evaluate(r, changed) for r in relators]
                    failed = [value != I for value in changed_images]
                    if any(failed):
                        witnesses[flipped] = {
                            "generators": [list(x) for x in generators],
                            "flipped_meridian": flipped + 1,
                            "original_relator_images": [list(x) for x in original_images],
                            "relator_images_after_single_inversion": [list(x) for x in changed_images],
                            "failed_relators_zero_based": [i for i, bad in enumerate(failed) if bad],
                        }
                if all(witnesses):
                    break
            if all(witnesses):
                break
        if all(witnesses):
            break

    assert all(witnesses)
    for witness in witnesses:
        generators = tuple(tuple(x) for x in witness["generators"])
        assert all(determinant(x) == 1 for x in generators)
        assert all(evaluate(r, generators) == I for r in relators)
        changed = list(generators)
        changed[witness["flipped_meridian"] - 1] = inv(changed[witness["flipped_meridian"] - 1])
        assert any(evaluate(r, tuple(changed)) != I for r in relators)

    payload = {
        "stage": 413,
        "status": "single_meridian_nielsen_inversions_do_not_descend_to_group_endomorphisms",
        "source_presentation": "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
        "finite_group": {
            "name": "SL(2,F_3)",
            "order": 24,
            "matrix_convention": "row-major [a,b,c,d], acting by ordinary matrix multiplication",
            "identity": list(I),
        },
        "method": [
            "Enumerate all 24 determinant-one matrices over F_3.",
            "For each i, find a triple (M1,M2,M3) satisfying all three Borromean Wirtinger relators.",
            "Replace only Mi by Mi^{-1}, leaving the other two matrices fixed.",
            "At least one defining relator then has nonidentity image.",
        ],
        "witnesses": {f"invert_m{i+1}_only": witnesses[i] for i in range(3)},
        "checks": {
            "SL2F3_order_is_24": len(group) == 24,
            "all_three_original_relators_are_satisfied_in_each_witness": True,
            "each_single_generator_inversion_breaks_a_relator": True,
            "three_distinct_meridian_inversions_tested": True,
        },
        "conclusion": (
            "For each i=1,2,3, there is a homomorphism from the Borromean "
            "Wirtinger group to SL(2,F_3) under which the original relators "
            "vanish but the relators after the free-group substitution "
            "m_i -> m_i^{-1}, m_j -> m_j (j != i) do not all vanish. "
            "Therefore none of these three isolated generator inversions "
            "preserves the defining normal closure, so none descends to a "
            "group endomorphism in the fixed Wirtinger marking."
        ),
        "limitations": [
            "This rules out the literal Nielsen substitution that inverts one meridian and fixes the other two.",
            "It does not rule out a different automorphism sending meridians to conjugates of inverses, or a different peripheral marking.",
            "It does not classify all automorphisms of the Borromean group or all homeomorphisms of the link exterior.",
            "It does not contradict the homological coordinate correction of Stage 412; it shows that this diagonal correction is not itself induced by the naive free-group generator inversion.",
            "No equivalence or inequivalence of the original and candidate four-component link pairs is concluded."
        ],
        "verifier": "scripts/borromean_stage413_single_meridian_inversion_obstruction.py",
    }
    OUTPUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("SL(2,F_3) order 24: PASS")
    print("Three original relators vanish for each witness: PASS")
    print("Single inversion m1, m2, m3 breaks a relator: PASS")
    print("Stage 413: EXACT FINITE-QUOTIENT OBSTRUCTION")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
