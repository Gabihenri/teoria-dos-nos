#!/usr/bin/env python3
"""Stage 353: explicit lift attempts for the nontrivial A5 cocycle.

For one certified equivariant epimorphism K -> A5, find short preimages of
tau^-1, compute their norms in the Schreier presentation, and test whether
those norms vanish in K_ab or admit very small Van Kampen certificates.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
A5_CERT = ROOT / "certificados/borromean_stage352_A5_equivariant_search.json"
KERNEL = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"
ABELIAN = ROOT / "certificados/borromean_stage347_integral_H1_kernel_abelianization.json"
OUT = ROOT / "certificados/borromean_stage353_A5_cocycle_lift_attempt.json"
NAMES = [f"s{i}" for i in range(1, 10)]
ID = (0, 1, 2, 3, 4)


def pmul(p, q):
    return tuple(p[q[i]] for i in range(5))


def pinv(p):
    out = [0] * 5
    for i, x in enumerate(p):
        out[x] = i
    return tuple(out)


def reduce_word(word):
    out = []
    for name, exponent in word:
        if out and out[-1][0] == name and out[-1][1] == -exponent:
            out.pop()
        else:
            out.append((name, exponent))
    return out


def inverse_word(word):
    return [(name, -exponent) for name, exponent in reversed(word)]


def multiply_words(*words):
    return reduce_word([letter for word in words for letter in word])


def evaluate(word, images):
    value = ID
    for name, exponent in word:
        image = images[name]
        value = pmul(value, image if exponent == 1 else pinv(image))
    return value


def apply_sigma(word, action):
    pieces = []
    for name, exponent in word:
        image = action[name]
        pieces.extend(image if exponent == 1 else inverse_word(image))
    return reduce_word(pieces)


def exponent_vector(word):
    return [sum(e for name, e in word if name == g) for g in NAMES]


def van_kampen_factors(relators):
    letters = [(g, e) for g in NAMES for e in (1, -1)]
    conjugators = [[]] + [[x] for x in letters]
    factors = []
    for u in conjugators:
        for relator in relators:
            for r in (relator, inverse_word(relator)):
                factors.append(multiply_words(u, r, inverse_word(u)))
    return factors


def main():
    a5 = json.loads(A5_CERT.read_text(encoding="utf-8"))
    kernel = json.loads(KERNEL.read_text(encoding="utf-8"))
    abelian = json.loads(ABELIAN.read_text(encoding="utf-8"))
    example = a5["nonabelian_examples"][0]
    rho = {name: tuple(value) for name, value in example["rho"].items()}
    tau = tuple(example["tau"])
    target = pinv(tau)
    schreier = kernel["kernel_presentation"]["generators"]
    action = {
        name: [(g, int(e)) for g, e in word]
        for name, word in kernel["induced_sigma"]["generator_images"].items()
    }
    relators = [[(g, int(e)) for g, e in word]
                for word in kernel["kernel_presentation"]["relators"]]

    K_images = {name: evaluate(word, rho) for name, word in schreier.items()}
    assert evaluate([("s1", -1), ("s4", -1)], K_images) == target

    # A shortest preimage found by breadth-first search in the Cayley graph.
    k0 = [("s1", -1), ("s4", -1)]
    norm0 = multiply_words(k0, apply_sigma(k0, action),
                           apply_sigma(apply_sigma(k0, action), action))
    assert evaluate(norm0, K_images) == ID

    U = abelian["abelianization"]["smith_left_transform"]
    F = abelian["abelianization"]["free_quotient_action"]
    import sympy as sp
    Umat = sp.Matrix(U)
    Fmat = sp.Matrix(F)
    v0 = sp.Matrix(exponent_vector(norm0))
    smith0 = Umat * v0
    free0 = smith0[3:9, :]
    assert list(free0) == [-1, 0, 2, -1, 1, -1]
    k0_coords = Umat * sp.Matrix(exponent_vector(k0))
    k0_free = k0_coords[3:9, :]
    Nmat = sp.eye(6) + Fmat + Fmat**2
    assert Nmat * k0_free == free0
    assert any(x != 0 for x in free0)

    # A commutator preimage has zero abelianization by construction.
    k1 = [("s5", 1), ("s3", 1), ("s5", -1), ("s3", -1)]
    assert evaluate(k1, K_images) == target
    assert exponent_vector(k1) == [0] * 9
    norm1 = multiply_words(k1, apply_sigma(k1, action),
                           apply_sigma(apply_sigma(k1, action), action))
    assert evaluate(norm1, K_images) == ID
    assert exponent_vector(norm1) == [0] * 9

    # Exhaust all one-, two-, and three-factor normal-closure products
    # with conjugators of reduced length at most one.
    factors = van_kampen_factors(relators)
    norm1_key = tuple(norm1)
    one_factor = any(tuple(f) == norm1_key for f in factors)
    pair_products = {}
    for i, f in enumerate(factors):
        for j, g in enumerate(factors):
            pair_products.setdefault(tuple(multiply_words(f, g)), (i, j))
    two_factor = norm1_key in pair_products
    three_factor = False
    triple_indices = None
    for k, f in enumerate(factors):
        needed = tuple(multiply_words(norm1, inverse_word(f)))
        if needed in pair_products:
            triple_indices = (*pair_products[needed], k)
            three_factor = True
            break
    assert not one_factor and not two_factor and not three_factor

    payload = {
        "stage": 353,
        "status": "quotient_cocycle_lift_attempt_not_resolved",
        "chosen_equivariant_representation": {
            "rho": {k: list(v) for k, v in rho.items()},
            "tau": list(tau),
            "K_image_order": 60
        },
        "quotient_cocycle": {
            "representative": list(target),
            "meaning": "tau^-1 in A5",
            "known_nontrivial_in_H1": True
        },
        "short_preimage": {
            "word": [[g, e] for g, e in k0],
            "word_length": len(k0),
            "image": list(evaluate(k0, K_images)),
            "norm_word": [[g, e] for g, e in norm0],
            "norm_length": len(norm0),
            "norm_smith_coordinates": [int(x) for x in smith0],
            "free_abelian_coordinates": [int(x) for x in free0],
            "conclusion": "This preimage is not a cocycle in K because its norm is nonzero in K_ab."
        },
        "commutator_preimage": {
            "word": [[g, e] for g, e in k1],
            "word_length": len(k1),
            "image": list(evaluate(k1, K_images)),
            "abelianization": [0] * 9,
            "norm_word": [[g, e] for g, e in norm1],
            "norm_length": len(norm1),
            "norm_exponent_vector": exponent_vector(norm1),
            "conclusion": "The abelianized norm obstruction vanishes, but identity in K has not been established."
        },
        "bounded_van_kampen_search": {
            "relators": len(relators),
            "conjugator_length_bound": 1,
            "normal_closure_factors_bound": 3,
            "candidate_conjugates": len(factors),
            "distinct_ordered_pair_products": len(pair_products),
            "one_factor_certificate_found": one_factor,
            "two_factor_certificate_found": two_factor,
            "three_factor_certificate_found": three_factor,
            "scope": "A negative search result within these finite bounds is inconclusive."
        },
        "checks": {
            "short_preimage_maps_to_tau_inverse": True,
            "short_preimage_norm_maps_to_identity_in_A5": True,
            "short_preimage_norm_nonzero_in_K_ab": True,
            "commutator_preimage_maps_to_tau_inverse": True,
            "commutator_preimage_has_zero_abelianization": True,
            "commutator_preimage_norm_maps_to_identity_in_A5": True,
            "commutator_preimage_norm_has_zero_exponent_vector": True,
            "bounded_van_kampen_search_exhaustive_within_limits": True
        },
        "interpretation": [
            "The nontrivial A5 cocycle does not lift by the shortest preimage tested.",
            "A commutator preimage removes the abelianized norm obstruction.",
            "The remaining norm word has not been proved trivial or nontrivial in K.",
            "No conclusion about H1(C3,K) follows yet."
        ],
        "verifier": "scripts/borromean_stage353_A5_cocycle_lift_attempt.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Short lift norm length:", len(norm0))
    print("Short lift norm free coordinates:", [int(x) for x in free0])
    print("Commutator lift norm length:", len(norm1))
    print("Bounded Van Kampen certificate found:", three_factor)


if __name__ == "__main__":
    main()
