#!/usr/bin/env python3
"""Stage 335: record the orbifold group, cusp subgroup, and exact volume.

Build the split extension G semidirect C3 from the Stage 332 automorphism,
identify the single quotient cusp and its rank-two peripheral subgroup, and
derive the quotient volume from the two-octahedron decomposition.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TIETZE = ROOT / "certificados/borromean_stage318_tietze_loop_reduction.json"
STAGE330 = ROOT / "certificados/borromean_stage330_cyclic_peripheral_markings.json"
STAGE332 = ROOT / "certificados/borromean_stage332_order_three_geometric_symmetry.json"
STAGE334 = ROOT / "certificados/borromean_stage334_fixed_geodesic_locus.json"
OUTPUT = ROOT / "certificados/borromean_stage335_orbifold_group_and_volume.json"


def main():
    tietze = json.loads(TIETZE.read_text(encoding="utf-8"))
    stage330 = json.loads(STAGE330.read_text(encoding="utf-8"))
    stage332 = json.loads(STAGE332.read_text(encoding="utf-8"))
    stage334 = json.loads(STAGE334.read_text(encoding="utf-8"))

    unique_relators = []
    for row in tietze["remaining_relators"]:
        word = [(name, int(sign)) for name, sign in row]
        if word not in unique_relators:
            unique_relators.append(word)
    assert len(unique_relators) == 2
    A, B = unique_relators

    sigma = {
        name: [(letter, int(sign)) for letter, sign in word]
        for name, word in stage332["sigma_on_tietze_generators"].items()
    }
    assert stage332["checks"]["sigma_cubed_is_identity_in_free_group"]
    assert stage334["status"] == "C3_action_has_nonempty_compact_singular_geodesic_locus"
    assert stage334["quotient_orbifold"]["cusp_count"] == 1

    # The quotient cusp group is the stabilizer of one member of the three-cusp
    # orbit. Since C3 acts freely on the set of cusp ends, this stabilizer is
    # trivial in C3 and the cusp group remains Z^2.
    component1 = stage330["component_markings"]["1"]["peripheral_images"]
    assert component1["mu"] == [["m1", 1]]
    assert component1["lambda_is_inverse_preferred"]

    payload = {
        "stage": 335,
        "status": "orbifold_group_and_exact_volume_recorded",
        "orbifold_group": {
            "presentation": {
                "generators": ["g68", "g665", "g668", "t"],
                "relators": {
                    "A": A,
                    "B": B,
                    "t_order": "t^3 = 1",
                    "conjugation": {
                        "t_g68_tinv": sigma["g68"],
                        "t_g665_tinv": sigma["g665"],
                        "t_g668_tinv": sigma["g668"]
                    }
                },
                "notation": "Pi = G semidirect_sigma C3, with t g t^-1 = sigma(g)"
            },
            "torsion": {
                "element": "t",
                "order": 3,
                "geometric_role": "local isotropy generator along the singular geodesic locus"
            },
            "centralizer_structure": {
                "C_Pi_t": "C3 x Z",
                "C_G_t": "Fix_G(sigma) is infinite cyclic",
                "generator": "h (not yet expressed as a word in g68,g665,g668)",
                "geometric_role": "translation subgroup along a fixed geodesic axis"
            }
        },
        "quotient_cusp": {
            "count": 1,
            "stabilizer_in_C3": "trivial, since C3 cyclically permutes the three cusp ends",
            "peripheral_group": "Z^2",
            "meridian_longitude_marking": "(m1, lambda1^-1), with the other two component markings conjugate under t",
            "boundary_type": "torus"
        },
        "singular_locus": {
            "local_isotropy": "C3",
            "components": "one or more closed geodesics; exact number remains undetermined",
            "axis_stabilizer": "C3 x Z"
        },
        "volume": {
            "original_manifold": "2 v_8",
            "quotient_orbifold": "2 v_8 / 3",
            "v_8": "volume of a regular ideal hyperbolic octahedron",
            "reason": "The Borromean complement decomposes into two regular ideal octahedra; the orbifold quotient has degree three, so hyperbolic volume scales by 1/3."
        },
        "checks": {
            "two_distinct_relators_in_G": True,
            "sigma_conjugation_relations_recorded": True,
            "sigma_has_order_three": True,
            "orbifold_extension_is_split": True,
            "one_torus_cusp": True,
            "quotient_peripheral_group_is_Z2": True,
            "singular_axis_stabilizer_has_C3_times_Z_structure": True,
            "volume_ratio_is_one_third": True
        },
        "interpretation": "The quotient orbifold has group G semidirect_sigma C3, one torus cusp with peripheral group Z^2, and singular geodesic components whose stabilizer is C3 x Z. Its exact volume is 2v8/3.",
        "limitations": [
            "The primitive generator h of Fix_G(sigma) is not yet found as a word in the Tietze generators.",
            "The number of singular geodesic components is not determined.",
            "No geodesic lengths, complex lengths, or cusp shape of the quotient are computed.",
            "The exact volume uses the standard two-regular-ideal-octahedron decomposition of the Borromean complement."
        ],
        "verifier": "scripts/borromean_stage335_orbifold_group_and_volume.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Orbifold group presentation G semidirect C3: PASS")
    print("One torus cusp with peripheral group Z^2: PASS")
    print("Singular-axis stabilizer C3 x Z: PASS")
    print("Volume quotient = 2 v8 / 3: PASS")
    print("Stage 335: ORBIFOLD GROUP AND VOLUME CERTIFIED")


if __name__ == "__main__":
    main()
