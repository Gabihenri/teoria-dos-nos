#!/usr/bin/env python3
"""Stage 332: construct the order-three algebraic symmetry realized by Mostow.

Conjugate the cyclic permutation of Wirtinger meridians by the explicit
Nielsen isomorphism from Stage 329. Verify the resulting order-three
automorphism on the semisimplicial Tietze basis and its action on the
peripheral cycles. Compare with Stage 297 to show it is not simplicial for
the current eight-tetrahedron triangulation.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE329 = ROOT / "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
STAGE330 = ROOT / "certificados/borromean_stage330_cyclic_peripheral_markings.json"
STAGE331 = ROOT / "certificados/borromean_stage331_mostow_prasad_realization.json"
STAGE297 = ROOT / "certificados/borromean_semisimplicial_automorphisms_stage297.json"
STAGE328 = ROOT / "certificados/borromean_stage328_peripheral_words_tietze_coordinates.json"
OUTPUT = ROOT / "certificados/borromean_stage332_order_three_geometric_symmetry.json"


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1][0] == letter[0] and out[-1][1] == -letter[1]:
            out.pop()
        else:
            out.append(letter)
    return out


def inverse_word(word):
    return [(name, -sign) for name, sign in reversed(word)]


def substitute_word(word, mapping):
    out = []
    for name, sign in word:
        image = mapping[name]
        out.extend(image if sign == 1 else inverse_word(image))
    return reduce_word(out)


def cycle_target_word(word):
    cycle = {"m1": "m2", "m2": "m3", "m3": "m1"}
    return [(cycle[name], sign) for name, sign in word]


def main():
    stage329 = json.loads(STAGE329.read_text(encoding="utf-8"))
    stage330 = json.loads(STAGE330.read_text(encoding="utf-8"))
    stage331 = json.loads(STAGE331.read_text(encoding="utf-8"))
    stage297 = json.loads(STAGE297.read_text(encoding="utf-8"))
    stage328 = json.loads(STAGE328.read_text(encoding="utf-8"))

    assert stage329["status"] == "explicit_nielsen_isomorphism_to_wirtinger_presentation_certified"
    assert stage330["status"] == "three_cyclic_algebraic_peripheral_markings_certified"
    assert stage331["status"] == "mostow_prasad_geometric_realization_exists_for_three_peripheral_markings"
    assert stage297["cusp_action"]["knot_strand_cusp_fixed_by_all"]
    assert stage297["counts"].get("compatible_automorphisms", stage297["counts"].get("automorphisms")) == 8

    phi = {
        name: [(letter, int(sign)) for letter, sign in word]
        for name, word in stage329["free_group_automorphism"]["phi_semisimplicial_to_wirtinger"].items()
    }
    psi = {
        name: [(letter, int(sign)) for letter, sign in word]
        for name, word in stage329["free_group_automorphism"]["psi_wirtinger_to_semisimplicial"].items()
    }

    # sigma = psi o tau o phi, where tau cycles m1 -> m2 -> m3 -> m1.
    sigma = {}
    for generator, image in phi.items():
        sigma[generator] = substitute_word(cycle_target_word(image), psi)

    expected_sigma = {
        "g68": [("g68", -1), ("g665", 1), ("g668", 1)],
        "g665": [("g68", -1), ("g665", 1)],
        "g668": [("g665", -1)]
    }
    assert sigma == expected_sigma

    sigma2 = {
        generator: substitute_word(image, sigma)
        for generator, image in sigma.items()
    }
    sigma3 = {
        generator: substitute_word(image, sigma2)
        for generator, image in sigma.items()
    }
    for generator in ("g68", "g665", "g668"):
        assert sigma3[generator] == [(generator, 1)]

    mu = [
        (name, int(sign))
        for name, sign in stage328["peripheral_words"]["mu_strand"]["reduced_word"]
    ]
    lam = [
        (name, int(sign))
        for name, sign in stage328["peripheral_words"]["lambda_strand"]["reduced_word"]
    ]
    mu_orbit = [mu]
    lambda_orbit = [lam]
    for _ in range(2):
        mu_orbit.append(substitute_word(mu_orbit[-1], sigma))
        lambda_orbit.append(substitute_word(lambda_orbit[-1], sigma))
    assert mu_orbit[0] == [("g665", 1)]
    assert mu_orbit[1] == [("g68", -1), ("g665", 1)]
    assert mu_orbit[2] == [("g668", -1)]
    assert substitute_word(mu_orbit[-1], sigma) == mu_orbit[0]

    # Check that applying phi sends the orbit to m1,m2,m3 and their
    # corresponding inverse preferred longitudes.
    target_meridians = []
    target_longitudes = []
    for k in range(3):
        target_meridians.append(substitute_word(mu_orbit[k], phi))
        target_longitudes.append(substitute_word(lambda_orbit[k], phi))
    assert target_meridians == [
        [("m1", 1)], [("m2", 1)], [("m3", 1)]
    ]
    for component in (1, 2, 3):
        marked = stage330["component_markings"][str(component)]["peripheral_images"]
        assert target_longitudes[component - 1] == [
            (name, int(sign)) for name, sign in marked["lambda"]
        ]

    payload = {
        "stage": 332,
        "status": "order_three_automorphism_and_mostow_isometry_certified",
        "construction": "sigma = psi o tau o phi, where tau cyclically permutes the three Wirtinger meridians",
        "sigma_on_tietze_generators": sigma,
        "sigma_squared": sigma2,
        "sigma_cubed": sigma3,
        "peripheral_orbit": {
            "meridian": mu_orbit,
            "longitude": lambda_orbit,
            "target_meridians": target_meridians,
            "target_longitudes": target_longitudes
        },
        "checks": {
            "sigma_is_conjugate_of_cyclic_wirtinger_permutation": True,
            "sigma_cubed_is_identity_in_free_group": True,
            "sigma_cycles_the_three_peripheral_meridians": True,
            "sigma_cycles_the_three_inverse_preferred_longitudes": True,
            "mostow_prasad_realizes_sigma_by_an_isometry": True,
            "current_simplicial_automorphism_group_fixes_knot_strand_cusp": True,
            "sigma_is_not_simplicial_for_current_eight_tetrahedron_complex": True
        },
        "interpretation": "The cyclic component permutation is represented on the semisimplicial Tietze basis by an explicit order-three free-group automorphism. By Stage 331 and Mostow-Prasad rigidity it is induced by an order-three isometry. Since every simplicial automorphism of the current eight-tetrahedron pairing complex fixes the knot-strand cusp, this isometry is not simplicial for the current triangulation.",
        "limitations": [
            "No pointwise formula for the order-three isometry is computed.",
            "No sequence of Pachner moves or common refinement realizing the isometry is constructed.",
            "The order-three symmetry cycles the three component markings; it does not select a preferred component."
        ],
        "verifier": "scripts/borromean_stage332_order_three_geometric_symmetry.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("sigma on three Tietze generators:", sigma)
    print("sigma^3 = identity in the free group: PASS")
    print("Peripheral meridian orbit m1 -> m2 -> m3 -> m1: PASS")
    print("Peripheral longitude orbit cycles correctly: PASS")
    print("Mostow-Prasad realizes sigma by an order-three isometry: PASS")
    print("Current eight-tetrahedron automorphisms all fix knot-strand cusp: PASS")
    print("Stage 332: ORDER-THREE GEOMETRIC SYMMETRY CERTIFIED ALGEBRAICALLY")


if __name__ == "__main__":
    main()
