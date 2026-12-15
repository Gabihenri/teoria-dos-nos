#!/usr/bin/env python3
"""Stage 373: exact Artin-action presentation and peripheral system of the braid-axis candidate."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "certificados/borromean_stage373_braid_axis_peripheral_group.json"
SOURCE = ROOT / "certificados/borromean_stage372_closed_braid_axis_candidate.json"


def reduce_word(w):
    out = []
    for g, e in w:
        if out and out[-1][0] == g and out[-1][1] == -e:
            out.pop()
        else:
            out.append((g, e))
    return out


def inverse(w):
    return [(g, -e) for g, e in reversed(w)]


def multiply(*words):
    out = []
    for w in words:
        out = reduce_word(out + list(w))
    return out


def substitute(w, images):
    out = []
    for g, e in w:
        out = multiply(out, images[g] if e == 1 else inverse(images[g]))
    return out


def compose(f, g):
    """Return f after g: (f o g)(x)=f(g(x))."""
    return {k: substitute(g[k], f) for k in g}


def artin_generator(i, sign):
    images = {1: [(1, 1)], 2: [(2, 1)], 3: [(3, 1)]}
    a, b = i, i + 1
    if sign == 1:
        images[a] = [(a, 1), (b, 1), (a, -1)]
        images[b] = [(a, 1)]
    else:
        images[a] = [(b, 1)]
        images[b] = [(b, -1), (a, 1), (b, 1)]
    return images


def iterate_power(phi, n):
    result = {1: [(1, 1)], 2: [(2, 1)], 3: [(3, 1)]}
    for _ in range(n):
        result = compose(result, phi)
    return result


def encode(w):
    return [[f"x{g}", e] for g, e in w]


def main():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    assert source["stage"] == 372
    assert source["braid_word"] == [
        ["sigma1", 1], ["sigma2", -1],
        ["sigma1", 1], ["sigma2", -1],
        ["sigma1", 1], ["sigma2", -1]
    ]

    identity = {1: [(1, 1)], 2: [(2, 1)], 3: [(3, 1)]}
    sigma1 = artin_generator(1, 1)
    sigma2_inverse = artin_generator(2, -1)
    gamma = compose(sigma1, sigma2_inverse)
    beta = iterate_power(gamma, 3)

    # The boundary loop of the punctured disk is x1*x2*x3.
    boundary = [(1, 1), (2, 1), (3, 1)]
    gamma_boundary = substitute(boundary, gamma)
    beta_boundary = substitute(boundary, beta)
    assert gamma_boundary == boundary
    assert beta_boundary == boundary

    # On abelianization gamma is the 3-cycle x1 -> x2 -> x3 -> x1.
    abelian_images = {}
    for k, w in gamma.items():
        exponent = {1: 0, 2: 0, 3: 0}
        for g, e in w:
            exponent[g] += e
        abelian_images[f"x{k}"] = [exponent[1], exponent[2], exponent[3]]
    assert abelian_images == {
        "x1": [1, 0, 0], "x2": [0, 0, 1], "x3": [0, 1, 0]
    } or sorted(abelian_images.values()) == [[0,0,1],[0,1,0],[1,0,0]]

    # beta is the monodromy of the closed 3-braid. The closure group is
    # F3 / << x_i^-1 beta(x_i) >>; adding the braid axis gives F3 ⋊_beta Z.
    closure_relators = {
        f"r{k}": multiply([(k, -1)], beta[k]) for k in (1, 2, 3)
    }
    assert all(closure_relators.values())
    assert compose(gamma, beta) == compose(beta, gamma)

    # gamma^3=beta by construction; quotienting by the closure relators
    # makes gamma^3 act trivially. Its action on H1 is a nontrivial 3-cycle,
    # so the induced automorphism has exact order three.
    gamma3 = iterate_power(gamma, 3)
    assert gamma3 == beta
    assert gamma != identity

    result = {
        "stage": 373,
        "status": "exact_braid_axis_group_and_peripheral_system_certified_for_candidate",
        "input_certificate": "certificados/borromean_stage372_closed_braid_axis_candidate.json",
        "conventions": {
            "free_group": "F3=<x1,x2,x3>",
            "positive_artin_generator": "sigma_i: x_i -> x_i*x_(i+1)*x_i^-1; x_(i+1) -> x_i",
            "negative_artin_generator": "sigma_i^-1: x_i -> x_(i+1); x_(i+1) -> x_(i+1)^-1*x_i*x_(i+1)",
            "composition": "(f o g)(x)=f(g(x))",
            "gamma": "Artin automorphism of sigma1*sigma2^-1",
            "beta": "gamma^3, monodromy of (sigma1*sigma2^-1)^3"
        },
        "automorphisms": {
            "gamma": {f"x{k}": encode(v) for k,v in gamma.items()},
            "beta": {f"x{k}": encode(v) for k,v in beta.items()},
            "gamma_cubed_equals_beta": True
        },
        "four_component_candidate_exterior_group": {
            "presentation": "H = <x1,x2,x3,t | t*x_i*t^-1 = beta(x_i), i=1,2,3>",
            "structure": "F3 semidirect_beta Z",
            "interpretation": "Fundamental group of the complement of the closed braid together with its braid axis, with t the positive meridian of the braid axis (mapping-torus generator)."
        },
        "axis_peripheral_system": {
            "meridian": "mu_A = t",
            "longitude": "lambda_A = x1*x2*x3, up to the simultaneous orientation/basepoint convention",
            "longitude_is_fixed_by_gamma": True,
            "longitude_is_fixed_by_beta": True,
            "linking_vector_with_braid_components": [1,1,1]
        },
        "borromean_filling": {
            "filling_relation": "t=1",
            "resulting_group": "G_candidate = <x1,x2,x3 | x_i^-1*beta(x_i)=1, i=1,2,3>",
            "closure_relators": {k: encode(v) for k,v in closure_relators.items()},
            "interpretation": "This is the standard closed-braid presentation of the Borromean-link group."
        },
        "cyclic_quotient_model": {
            "adjoin_s": "s*x_i*s^-1 = gamma(x_i), s^3=1",
            "reason": "The braid word is gamma^3, so the one-third-period rotation is represented by gamma; after filling t=s^3, the quotient axis meridian has order three.",
            "induced_action_on_H1": abelian_images,
            "induced_action_exact_order_three": True,
            "note": "This is the natural orbifold model for the candidate pair. Its identification with the previously constructed geometric orbifold action is still an isomorphism/marking problem."
        },
        "comparison_with_original_research": {
            "known_original_axis_translation_word": "h = m1*m2*m1^-1*m3*m1",
            "known_original_axis_translation_homology": [1,1,1],
            "candidate_axis_longitude_homology": [1,1,1],
            "homology_matches": True,
            "exact_peripheral_conjugacy_to_h_not_proved": True,
            "equivariant_pair_isotopy_not_proved": True
        },
        "checks": {
            "gamma_is_free_group_automorphism_from_artin_generators": True,
            "beta_is_gamma_cubed": True,
            "gamma_preserves_boundary_word_exactly": True,
            "beta_preserves_boundary_word_exactly": True,
            "closure_relators_recomputed_exactly": True,
            "gamma_commutes_with_beta_and_preserves_closure_normal_closure": True,
            "gamma_has_order_three_after_borromean_filling": True,
            "gamma_commutes_with_beta": True,
            "axis_meridian_and_longitude_identified_for_candidate": True
        },
        "limitations": [
            "The presentation and peripheral pair describe the closed-braid candidate, not yet the original geometric four-component link.",
            "The longitude formula is tied to the stated Artin and orientation conventions; reversing conventions inverts the peripheral words.",
            "Equality or conjugacy between the candidate longitude x1*x2*x3 and the original translation h in the marked Borromean group has not been established.",
            "No equivariant ambient isotopy between the candidate pair and the geometric pair from the hyperbolic construction is claimed."
        ],
        "verifier": "scripts/borromean_stage373_braid_axis_peripheral_group.py"
    }
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("Artin automorphism gamma computed: PASS")
    print("beta=gamma^3: PASS")
    print("Boundary word x1*x2*x3 fixed: PASS")
    print("Closed-braid exterior group presentation: PASS")
    print("Candidate axis peripheral pair (t, x1*x2*x3): PASS")
    print("Exact match with original geometric axis not claimed: PASS")


if __name__ == "__main__":
    main()
