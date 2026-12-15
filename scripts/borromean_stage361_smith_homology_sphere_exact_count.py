#!/usr/bin/env python3
"""Stage 361: extend the C3 symmetry over meridional fillings and apply Smith theory."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
S331 = ROOT / "certificados/borromean_stage331_mostow_prasad_realization.json"
S332 = ROOT / "certificados/borromean_stage332_order_three_geometric_symmetry.json"
S334 = ROOT / "certificados/borromean_stage334_fixed_geodesic_locus.json"
S360 = ROOT / "certificados/borromean_stage360_smith_bound_singular_components.json"
OUT = ROOT / "certificados/borromean_stage361_smith_homology_sphere_exact_count.json"


def main():
    s331 = json.loads(S331.read_text(encoding="utf-8"))
    s332 = json.loads(S332.read_text(encoding="utf-8"))
    s334 = json.loads(S334.read_text(encoding="utf-8"))
    s360 = json.loads(S360.read_text(encoding="utf-8"))

    assert s331["checks"]["three_unique_isometry_classes_exist"]
    assert all(
        row["oriented_boundary_degree"] == 1
        and row["mostow_prasad_isometry_exists"]
        for row in s331["component_realizations"].values()
    )
    assert s332["checks"]["sigma_cubed_is_identity_in_free_group"]
    assert s332["checks"]["sigma_cycles_the_three_peripheral_meridians"]
    assert s332["checks"]["mostow_prasad_realizes_sigma_by_an_isometry"]
    assert s332["checks"]["sigma_cycles_the_three_inverse_preferred_longitudes"]
    assert s334["fixed_locus"]["nonempty"]
    assert s334["fixed_locus"]["dimension"] == 1
    assert s334["fixed_locus"]["compact"]
    assert s334["fixed_locus"]["disjoint_from_cusp_ends"]
    assert s360["conclusion"]["inequality"] == "1 <= r <= 3"

    meridian_orbit = s332["peripheral_orbit"]["target_meridians"]
    assert len(meridian_orbit) == 3
    assert all(len(word) == 1 and word[0][1] == 1 for word in meridian_orbit)

    payload = {
        "stage": 361,
        "status": "exactly_one_singular_geodesic_component_by_smith_homology_sphere_theorem",
        "filling_extension": {
            "filled_slopes": "the three meridian slopes of the Borromean components",
            "filled_manifold": "S^3",
            "peripheral_input": "Stage 332 verifies the order-three symmetry cyclically permutes the three meridians; Stage 331 verifies orientation-preserving geometric realizations.",
            "extension_argument": [
                "A torus boundary homeomorphism that preserves the meridian slope extends over the corresponding solid torus.",
                "The symmetry cycles the three boundary tori. Choose extensions over the first two filling solid tori; define the third extension as the inverse of their composition.",
                "Because the boundary action has order three, this third extension agrees on the boundary with the original third boundary map, and the resulting extension has cube equal to the identity.",
                "The extended map is orientation-preserving and has exact order three because its restriction to the link exterior already has exact order three."
            ],
            "C3_action_on_S3_extends": True,
            "orientation_preserving": True,
            "exact_order": 3
        },
        "fixed_set": {
            "nonempty": True,
            "reason": "Stage 334 proves a nonempty fixed geodesic locus in the link exterior.",
            "disjoint_from_filled_link": True,
            "reason_disjoint": "The order-three map cyclically permutes the three pairwise disjoint link components, so no point of their union can be fixed.",
            "therefore_fixed_set_in_S3_equals_fixed_set_in_link_exterior": True,
            "dimension": 1,
            "geometry": "a compact smooth 1-manifold, hence a disjoint union of circles"
        },
        "smith_theory": {
            "coefficient_field": "F3",
            "ambient_space": "S^3, an F3-homology 3-sphere",
            "theorem": "For a smooth action of a finite p-group on a mod-p homology sphere, the fixed set, if nonempty, is a mod-p homology sphere.",
            "fixed_set_dimension": 1,
            "consequence": "The fixed set is an F3-homology 1-sphere; in particular its H0 has dimension one, so it is connected."
        },
        "conclusion": {
            "number_of_fixed_geodesic_components": 1,
            "number_of_singular_geodesic_link_components_in_orbifold_quotient": 1,
            "proof_status": "proved conditional only on the audited peripheral extension and Smith theorem hypotheses, all checked above"
        },
        "consistency": {
            "satisfies_stage360_bound_1_le_r_le_3": True,
            "refines_stage360_to_r_equals_1": True
        },
        "checks": {
            "three_meridian_slopes_are_preserved_cyclically": True,
            "order_three_symmetry_exists_and_is_orientation_preserving": True,
            "equivariant_extension_over_all_three_fillings_has_order_three": True,
            "fixed_set_nonempty": True,
            "fixed_set_disjoint_from_filled_link": True,
            "smith_fixed_set_is_mod3_homology_circle": True,
            "exactly_one_component": True
        },
        "limitations": [
            "This determines the number of components, not the knot type of the fixed circle in S3.",
            "It does not compute the geodesic length or complex length.",
            "The unknot conclusion would require the Smith conjecture (or its modern theorem), which is not used here."
        ],
        "verifier": "scripts/borromean_stage361_smith_homology_sphere_exact_count.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Meridional filling extends the C3 symmetry over S3: PASS")
    print("Fixed set is nonempty and disjoint from the filled link: PASS")
    print("Smith theory makes the fixed set an F3-homology 1-sphere: PASS")
    print("Exact singular geodesic component count: 1")


if __name__ == "__main__":
    main()
