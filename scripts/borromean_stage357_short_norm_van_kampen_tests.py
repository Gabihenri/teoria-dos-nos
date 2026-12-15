#!/usr/bin/env python3
"""Stage 357: Van Kampen tests for all short A5 preimage norms.

The focused workflow validates this stage independently of the full suite.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KERNEL = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"
LIFT = ROOT / "certificados/borromean_stage353_A5_cocycle_lift_attempt.json"
SHORT = ROOT / "certificados/borromean_stage356_short_A5_preimage_norm_search.json"
OUT = ROOT / "certificados/borromean_stage357_short_norm_van_kampen_tests.json"
NAMES = [f"s{i}" for i in range(1, 10)]
ID = (0, 1, 2, 3, 4)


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


def pmul(p, q):
    return tuple(p[q[i]] for i in range(5))


def pinv(p):
    out = [0] * 5
    for i, x in enumerate(p):
        out[x] = i
    return tuple(out)


def eval_perm(word, images):
    value = ID
    for name, exponent in word:
        image = images[name]
        value = pmul(value, image if exponent == 1 else pinv(image))
    return value


def main():
    kernel = json.loads(KERNEL.read_text(encoding="utf-8"))
    lift = json.loads(LIFT.read_text(encoding="utf-8"))
    short = json.loads(SHORT.read_text(encoding="utf-8"))
    relators = [tuple((g, int(e)) for g, e in w)
                for w in kernel["kernel_presentation"]["relators"]]
    rho = {name: tuple(value) for name, value in
           lift["chosen_equivariant_representation"]["rho"].items()}
    images = {}
    for name, word in kernel["kernel_presentation"]["generators"].items():
        value = ID
        for g, exponent in word:
            q = rho[g]
            value = pmul(value, q if exponent == 1 else pinv(q))
        images[name] = value

    candidates = short["all_zero_exponent_norm_candidates"]
    assert len(candidates) == 14
    targets = [tuple((g, int(e)) for g, e in item["norm_word"])
               for item in candidates]
    for target in targets:
        assert eval_perm(target, images) == ID
        assert all(x == 0 for x in
                   candidates[targets.index(target)]["norm_exponent_vector"])

    letters = [(g, e) for g in NAMES for e in (1, -1)]
    conjugators = [()] + [(x,) for x in letters]
    factors = []
    for u in conjugators:
        u_inv = inverse(u)
        for relator in relators:
            factors.append(multiply(u, relator, u_inv))
            factors.append(multiply(u, inverse(relator), u_inv))
    factor_set = set(factors)
    pair_products = {}
    for i, f in enumerate(factors):
        for j, g in enumerate(factors):
            pair_products.setdefault(multiply(f, g), (i, j))

    results = []
    for item, target in zip(candidates, targets):
        one = next((i for i, f in enumerate(factors) if f == target), None)
        pair = pair_products.get(target)
        triple = None
        if one is None and pair is None:
            for k, f in enumerate(factors):
                needed = multiply(target, inverse(f))
                if needed in pair_products:
                    triple = (*pair_products[needed], k)
                    break
        witness = None
        if one is not None:
            witness = {"factor_indices": [one], "factor_count": 1}
        elif pair is not None:
            witness = {"factor_indices": list(pair), "factor_count": 2}
        elif triple is not None:
            witness = {"factor_indices": list(triple), "factor_count": 3}
        if witness:
            reconstructed = multiply(*(factors[i] for i in witness["factor_indices"]))
            assert reconstructed == target
        results.append({
            "preimage_word": item["word"],
            "norm_length": item["norm_length"],
            "norm_word": item["norm_word"],
            "one_factor_certificate_found": one is not None,
            "two_factor_certificate_found": pair is not None,
            "three_factor_certificate_found": triple is not None,
            "van_kampen_witness": witness
        })

    payload = {
        "stage": 357,
        "status": "bounded_van_kampen_tests_completed_for_all_short_zero_exponent_norms",
        "search": {
            "short_preimage_norm_candidates": len(candidates),
            "conjugator_length_bound": 1,
            "conjugators": len(conjugators),
            "signed_relator_conjugates": len(factors),
            "ordered_pair_products_checked": len(factors) ** 2,
            "distinct_pair_products": len(pair_products),
            "maximum_normal_closure_factors": 3
        },
        "results": results,
        "summary": {
            "one_factor_certificates": sum(x["one_factor_certificate_found"] for x in results),
            "two_factor_certificates": sum(x["two_factor_certificate_found"] for x in results),
            "three_factor_certificates": sum(x["three_factor_certificate_found"] for x in results)
        },
        "interpretation": [
            "The tests are exhaustive for the 14 listed norms, conjugators of length at most one, and at most three signed relator conjugates.",
            "A found certificate proves the corresponding norm is trivial in K.",
            "No certificate within these bounds does not prove nontriviality in K.",
            "The A5 cocycle lifting question remains open unless a cocycle norm is certified."
        ],
        "verifier": "scripts/borromean_stage357_short_norm_van_kampen_tests.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Candidate norms:", len(results))
    print("Certificates:", payload["summary"])


if __name__ == "__main__":
    main()
