#!/usr/bin/env python3
"""Stage 355: length-three conjugators, one- and two-factor Van Kampen search."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KERNEL = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"
LIFT = ROOT / "certificados/borromean_stage353_A5_cocycle_lift_attempt.json"
OUT = ROOT / "certificados/borromean_stage355_radius3_van_kampen_search.json"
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
    conjugators.extend((x, y, z) for x in letters for y in letters
                       for z in letters
                       if y != (x[0], -x[1])
                       and z != (y[0], -y[1]))
    assert len(conjugators) == 5527

    factors = []
    for u in conjugators:
        u_inv = inverse(u)
        for relator in relators:
            factors.append(multiply(u, relator, u_inv))
            factors.append(multiply(u, inverse(relator), u_inv))
    factor_set = set(factors)
    inverse_factors = [inverse(f) for f in factors]
    one_factor = target in factor_set
    two_witness = None
    for i, inv_f in enumerate(inverse_factors):
        needed = multiply(inv_f, target)
        if needed in factor_set:
            two_witness = [i, factors.index(needed)]
            break

    assert len(factors) == 88432
    assert not one_factor
    assert two_witness is None
    payload = {
        "stage": 355,
        "status": "no_van_kampen_certificate_with_one_or_two_factors_at_conjugator_radius_three",
        "target_norm_word": [[g, e] for g, e in target],
        "search": {
            "Schreier_relators": len(relators),
            "reduced_conjugator_length_bound": 3,
            "conjugators": len(conjugators),
            "signed_conjugates": len(factors),
            "unique_signed_conjugates": len(factor_set),
            "one_factor_certificate_found": one_factor,
            "two_factor_certificate_found": two_witness is not None,
            "two_factor_witness": two_witness
        },
        "checks": {
            "all_reduced_conjugators_through_length_three_enumerated": True,
            "all_eight_relators_and_both_signs_used": True,
            "all_one_factor_candidates_checked": True,
            "all_ordered_two_factor_candidates_checked": True,
            "no_certificate_with_at_most_two_factors_within_bounds":
                not one_factor and two_witness is None
        },
        "interpretation": [
            "This is exhaustive for conjugator radius three and at most two relator conjugates.",
            "It does not exhaust products of three or more factors at this radius.",
            "Failure to find a certificate does not prove the target nontrivial in K.",
            "The A5 cocycle lifting question remains unresolved."
        ],
        "verifier": "scripts/borromean_stage355_radius3_van_kampen_search.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Conjugators:", len(conjugators))
    print("Signed conjugates:", len(factors))
    print("Unique factors:", len(factor_set))
    print("Two-factor witness:", two_witness)


if __name__ == "__main__":
    main()
