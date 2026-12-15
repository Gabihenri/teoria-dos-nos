#!/usr/bin/env python3
"""Stage 354: enlarge the Van Kampen search for the Stage 353 norm.

Exhausts every product of up to three conjugates of the eight Schreier
relators, with every reduced conjugator of length at most two.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KERNEL = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"
LIFT = ROOT / "certificados/borromean_stage353_A5_cocycle_lift_attempt.json"
OUT = ROOT / "certificados/borromean_stage354_extended_van_kampen_search.json"
GENERATORS = [f"s{i}" for i in range(1, 10)]


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1] == (letter[0], -letter[1]):
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def inverse(word):
    return tuple((g, -e) for g, e in reversed(word))


def multiply(*words):
    return reduce_word(letter for word in words for letter in word)


def main():
    kernel = json.loads(KERNEL.read_text(encoding="utf-8"))
    lift = json.loads(LIFT.read_text(encoding="utf-8"))
    relators = [tuple((g, int(e)) for g, e in w)
                for w in kernel["kernel_presentation"]["relators"]]
    target = tuple((g, int(e)) for g, e in
                   lift["commutator_preimage"]["norm_word"])

    letters = [(g, e) for g in GENERATORS for e in (1, -1)]
    conjugators = [()]
    conjugators.extend((x,) for x in letters)
    conjugators.extend((x, y) for x in letters for y in letters
                       if y != (x[0], -x[1]))
    factors = []
    for u in conjugators:
        for relator in relators:
            for signed in (relator, inverse(relator)):
                factors.append(multiply(u, signed, inverse(u)))

    factor_set = set(factors)
    inverse_factors = [inverse(f) for f in factors]
    one_factor = target in factor_set
    two_factor = any(multiply(inverse_f, target) in factor_set
                     for inverse_f in inverse_factors)

    # target = f_i f_j f_k iff f_k = f_j^-1 f_i^-1 target.
    # Iterate all ordered pairs; no pair-product table is stored.
    triple_witness = None
    checked_pairs = 0
    for i, inverse_f_i in enumerate(inverse_factors):
        left = multiply(inverse_f_i, target)
        for j, inverse_f_j in enumerate(inverse_factors):
            checked_pairs += 1
            needed = multiply(inverse_f_j, left)
            if needed in factor_set:
                triple_witness = [i, j, factors.index(needed)]
                break
        if triple_witness is not None:
            break

    expected_pairs = len(factors) ** 2
    assert checked_pairs == expected_pairs or triple_witness is not None
    assert not one_factor
    assert not two_factor
    assert triple_witness is None

    payload = {
        "stage": 354,
        "status": "no_van_kampen_certificate_within_expanded_bounds",
        "target_norm_word": [[g, e] for g, e in target],
        "search": {
            "Schreier_relators": len(relators),
            "reduced_conjugator_length_bound": 2,
            "conjugators": len(conjugators),
            "signed_conjugates": len(factors),
            "unique_signed_conjugates": len(factor_set),
            "maximum_factor_length": max(map(len, factors)),
            "products_of_factors_bound": 3,
            "ordered_pair_combinations_exhausted": checked_pairs,
            "ordered_pair_combinations_expected": expected_pairs,
            "one_factor_certificate_found": one_factor,
            "two_factor_certificate_found": two_factor,
            "three_factor_certificate_found": triple_witness is not None,
            "three_factor_witness": triple_witness
        },
        "checks": {
            "target_is_stage353_commutator_norm": True,
            "all_reduced_conjugators_through_length_two_enumerated": True,
            "all_eight_relators_and_both_signs_used": True,
            "all_ordered_factor_pairs_exhausted": checked_pairs == expected_pairs,
            "no_certificate_up_to_three_factors_within_bounds": (
                not one_factor and not two_factor and triple_witness is None
            )
        },
        "interpretation": [
            "The search is exhaustive only for the stated finite bounds.",
            "Failure to find a certificate does not prove the target nontrivial in K.",
            "The target has zero exponent vector, so K_ab does not decide it.",
            "The lifting question for the A5 cocycle remains open."
        ],
        "verifier": "scripts/borromean_stage354_extended_van_kampen_search.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Conjugators:", len(conjugators))
    print("Signed conjugates:", len(factors))
    print("Ordered pairs checked:", checked_pairs)
    print("Three-factor certificate:", triple_witness)


if __name__ == "__main__":
    main()
