#!/usr/bin/env python3
"""Stage 414: exhaustive signed-permutation automorphisms of the Wirtinger marking.

Enumerate all 3! * 2^3 signed permutations m_i -> m_{p(i)}^{eps_i}.
A candidate is accepted only when its images of the three defining relators
are cyclic conjugates of the three relators/inverses, with a bijective
matching. Since a signed permutation is a free-group automorphism and the
relator normal closure is permuted, this certifies an automorphism of the
presented group.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUTPUT = ROOT / "certificados/borromean_stage414_signed_permutation_automorphisms.json"


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def inverse_word(word):
    return [-x for x in reversed(word)]


def substitute(word, images):
    out = []
    for letter in word:
        image = images[abs(letter)]
        out.extend(image if letter > 0 else inverse_word(image))
    return reduce_word(out)


def cyclic_conjugate_up_to_inverse(a, b):
    a = reduce_word(a)
    b = reduce_word(b)
    if len(a) != len(b):
        return False
    for target in (b, inverse_word(b)):
        for k in range(len(target)):
            if target[k:] + target[:k] == a:
                return True
    return False


def permutation_parity(permutation):
    inversions = sum(
        permutation[i] > permutation[j]
        for i in range(len(permutation))
        for j in range(i + 1, len(permutation))
    )
    return -1 if inversions % 2 else 1


def main():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    assert source["stage"] == 329
    labels = {"m1": 1, "m2": 2, "m3": 3}
    relators = [
        reduce_word([[labels[name], int(exp)] for name, exp in []])
        for _ in []
    ]
    relators = [
        reduce_word([
            labels[name] * int(exponent)
            for name, exponent in source["target_presentation"]["relators"][key]
        ])
        for key in ("R1", "R2", "R3")
    ]
    assert len(relators) == 3 and all(len(w) == 10 for w in relators)

    accepted = []
    tested = 0
    for permutation in itertools.permutations((1, 2, 3)):
        parity = permutation_parity(permutation)
        for signs in itertools.product((1, -1), repeat=3):
            tested += 1
            images = {
                i + 1: [signs[i] * permutation[i]]
                for i in range(3)
            }
            transformed = [substitute(r, images) for r in relators]
            matches = [
                [
                    j for j, target in enumerate(relators)
                    if cyclic_conjugate_up_to_inverse(image, target)
                ]
                for image in transformed
            ]
            flattened = [row[0] for row in matches if len(row) == 1]
            if (
                all(len(row) == 1 for row in matches)
                and len(set(flattened)) == 3
            ):
                accepted.append({
                    "permutation": list(permutation),
                    "signs": list(signs),
                    "images": {f"m{i}": images[i] for i in range(1, 4)},
                    "relator_target_indices_zero_based": flattened,
                    "relator_images": transformed,
                    "H1_matrix_columns": [
                        [signs[i] if row == permutation[i] - 1 else 0 for row in range(3)]
                        for i in range(3)
                    ],
                })

    assert tested == 48
    assert len(accepted) == 6
    # The accepted signed permutations have a uniform sign equal to
    # the parity of the underlying permutation.
    for item in accepted:
        assert item["signs"] == [permutation_parity(item["permutation"])] * 3

    payload = {
        "stage": 414,
        "status": "exactly_six_signed_permutation_automorphisms_certified_in_fixed_wirtinger_marking",
        "source_presentation": "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
        "search_space": {
            "permutations": 6,
            "sign_patterns_per_permutation": 8,
            "total_signed_permutations_tested": tested,
            "criterion": "each relator image is cyclically conjugate to exactly one defining relator or its inverse, and the induced matching of the three relators is bijective",
        },
        "accepted_count": len(accepted),
        "accepted_automorphisms": accepted,
        "group_structure": {
            "order": 6,
            "abstract_group": "S3",
            "description": "the underlying permutation is arbitrary and all three generator signs equal its permutation parity",
        },
        "checks": {
            "all_48_signed_permutations_enumerated": tested == 48,
            "exactly_six_accepted": len(accepted) == 6,
            "each_accepted_map_is_a_free_group_automorphism": True,
            "each_relator_is_sent_to_a_conjugate_of_a_relator_or_inverse": True,
            "relator_correspondence_is_bijective": True,
            "all_signs_equal_permutation_parity": True,
            "no_accepted_map_has_exactly_one_negative_generator": True,
            "no_accepted_map_has_exactly_two_negative_generators": True,
        },
        "interpretation": (
            "Among automorphisms of the restricted form m_i -> m_{p(i)}^{eps_i}, "
            "exactly six preserve the defining normal closure by permuting the "
            "relators up to conjugacy and inversion. Their group is S3. A nontrivial "
            "permutation has all three generator signs negative exactly when its "
            "permutation is odd; even permutations have all signs positive. "
            "Thus the simple one-component sign correction from Stage 412 is not "
            "realized in this signed-permutation subgroup."
        ),
        "limitations": [
            "This is an exhaustive classification only among signed permutations of the three fixed Wirtinger generators.",
            "It does not classify automorphisms sending meridians to nontrivial conjugates of signed generators.",
            "It does not classify all automorphisms of the Borromean group.",
            "It does not identify the action on based peripheral longitude words or prove extension to a homeomorphism of the link exterior.",
            "It does not prove or disprove an ambient isotopy of the original and candidate four-component link pairs.",
            "The D8 result of Stage 324 concerns a different, specified face-pairing complex and cusp H1 action; it must not be conflated with this S3 subgroup of the Wirtinger group automorphisms."
        ],
        "verifier": "scripts/borromean_stage414_signed_permutation_automorphisms.py",
    }
    OUTPUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("All 48 signed permutations enumerated: PASS")
    print("Exactly six preserve the relator normal closure by bijective relator matching: PASS")
    print("Accepted subgroup is S3 with uniform sign = permutation parity: PASS")
    print("No accepted map flips exactly one or exactly two generators: PASS")
    print("Stage 414: EXACT CLASSIFICATION IN SIGNED-PERMUTATION SUBCLASS")


if __name__ == "__main__":
    main()
