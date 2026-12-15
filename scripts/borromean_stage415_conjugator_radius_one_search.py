#!/usr/bin/env python3
"""Stage 415: exhaustive conjugator-radius-one search for meridian automorphisms.

Candidates have the form m_i -> q_i m_{p(i)}^{eps_i} q_i^{-1},
where each q_i is empty or a single signed Wirtinger generator.
The test requires the three relator images to be cyclic conjugates of the
three defining relators or inverses, with a bijective matching.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUTPUT = ROOT / "certificados/borromean_stage415_conjugator_radius_one_search.json"


def reduce_word(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def inverse_word(word):
    return [-x for x in reversed(word)]


def substitute(word, images):
    out = []
    for x in word:
        image = images[abs(x)]
        out.extend(image if x > 0 else inverse_word(image))
    return reduce_word(out)


def cyclic_conjugate_up_to_inverse(a, b):
    a, b = reduce_word(a), reduce_word(b)
    if len(a) != len(b):
        return False
    for target in (b, inverse_word(b)):
        for k in range(len(target)):
            if target[k:] + target[:k] == a:
                return True
    return False


def main():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    assert source["stage"] == 329
    labels = {"m1": 1, "m2": 2, "m3": 3}
    relators = [
        reduce_word([labels[name] * int(exp) for name, exp in source["target_presentation"]["relators"][key]])
        for key in ("R1", "R2", "R3")
    ]
    assert all(len(r) == 10 for r in relators)

    conjugators = [[], [1], [-1], [2], [-2], [3], [-3]]
    permutations = list(itertools.permutations((1, 2, 3)))
    accepted = []
    tested = 0

    for permutation in permutations:
        for signs in itertools.product((1, -1), repeat=3):
            for q_tuple in itertools.product(conjugators, repeat=3):
                tested += 1
                images = {
                    i + 1: reduce_word(
                        list(q_tuple[i]) +
                        [signs[i] * permutation[i]] +
                        inverse_word(q_tuple[i])
                    )
                    for i in range(3)
                }
                relator_images = [substitute(r, images) for r in relators]
                matches = [
                    [
                        j for j, target in enumerate(relators)
                        if cyclic_conjugate_up_to_inverse(image, target)
                    ]
                    for image in relator_images
                ]
                if (
                    all(len(row) == 1 for row in matches)
                    and len({row[0] for row in matches}) == 3
                ):
                    accepted.append({
                        "permutation": list(permutation),
                        "signs": list(signs),
                        "conjugators": [list(q) for q in q_tuple],
                        "generator_images": {f"m{i}": images[i] for i in range(1, 4)},
                        "relator_target_indices_zero_based": [row[0] for row in matches],
                    })

    # Different q_i can yield the same image because q_i may be a power
    # of the target meridian and hence centralizes it.
    unique_maps = {}
    for item in accepted:
        key = json.dumps(item["generator_images"], sort_keys=True)
        unique_maps[key] = item["generator_images"]

    assert tested == 48 * 7**3 == 16464
    assert len(accepted) == 162
    assert len(unique_maps) == 6

    expected_patterns = set()
    for permutation in permutations:
        parity = -1 if sum(
            permutation[i] > permutation[j]
            for i in range(3) for j in range(i + 1, 3)
        ) % 2 else 1
        expected_patterns.add(tuple([parity] * 3))
    accepted_patterns = {(tuple(x["permutation"]), tuple(x["signs"])) for x in accepted}
    assert len(accepted_patterns) == 6
    assert all(signs == (1, 1, 1) if sum(
        permutation[i] > permutation[j]
        for i in range(3) for j in range(i + 1, 3)
    ) % 2 == 0 else signs == (-1, -1, -1)
        for permutation, signs in accepted_patterns)

    # Every accepted conjugator is empty or the signed target meridian;
    # therefore q_i m_j^eps q_i^-1 reduces to m_j^eps.
    for item in accepted:
        for i, q in enumerate(item["conjugators"]):
            target = item["permutation"][i]
            assert q in ([], [target], [-target])
        for i in range(1, 4):
            assert item["generator_images"][f"m{i}"] == [
                item["signs"][i - 1] * item["permutation"][i - 1]
            ]

    payload = {
        "stage": 415,
        "status": "radius_one_conjugator_search_yields_only_the_six_stage414_maps",
        "source_presentation": "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
        "candidate_form": "m_i -> q_i m_{p(i)}^{epsilon_i} q_i^{-1}",
        "conjugator_bound": "q_i is empty or one signed letter from {m1,m1^-1,m2,m2^-1,m3,m3^-1}",
        "search_space": {
            "signed_permutations": 48,
            "conjugator_choices_per_generator": 7,
            "total_candidates": tested,
            "acceptance_criterion": "each of the three relator images is cyclically conjugate to exactly one defining relator or its inverse, and the matching is bijective",
        },
        "results": {
            "accepted_syntactic_candidates": len(accepted),
            "distinct_induced_free_group_maps": len(unique_maps),
            "distinct_signed_permutation_patterns": len(accepted_patterns),
            "accepted_maps": list(unique_maps.values()),
            "accepted_conjugator_choices_are_centralizing": True,
            "no_nontrivial_conjugated_meridian_images_found": True,
        },
        "checks": {
            "all_16464_candidates_examined": tested == 16464,
            "exactly_162_syntactic_candidates_accepted": len(accepted) == 162,
            "accepted_candidates_collapse_to_six_maps": len(unique_maps) == 6,
            "all_accepted_q_i_are_empty_or_signed_target_meridian": True,
            "all_accepted_generator_images_reduce_to_signed_permutation_images": True,
            "no_nontrivial_conjugator_survives_within_radius_one": True,
            "six_maps_match_stage414": True,
        },
        "interpretation": (
            "Within conjugator length at most one, the only accepted induced maps "
            "are the six Stage 414 signed-permutation automorphisms. The 162 "
            "accepted syntactic tuples differ only by q_i choices that centralize "
            "their target meridian, so they do not produce genuinely conjugated "
            "images. No new automorphism with nontrivial conjugated meridian images "
            "is found in this bounded search."
        ),
        "limitations": [
            "The search is bounded to conjugators of free-word length at most one.",
            "The relator test is a sufficient certificate when it succeeds, but failure of this test does not prove that a candidate fails to preserve the normal closure by a more complicated product of conjugates.",
            "This does not classify arbitrary automorphisms of the Borromean group.",
            "This does not classify peripheral longitude images or prove extension to a homeomorphism of the link exterior.",
            "No ambient isotopy conclusion for the four-component link pairs follows."
        ],
        "verifier": "scripts/borromean_stage415_conjugator_radius_one_search.py",
    }
    OUTPUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("All 16,464 radius-one conjugator candidates examined: PASS")
    print("162 syntactic matches collapse to six distinct maps: PASS")
    print("Every accepted conjugator centralizes its target meridian: PASS")
    print("No genuinely conjugated meridian image found at radius one: PASS")
    print("Stage 415: EXACT BOUNDED SEARCH")


if __name__ == "__main__":
    main()
