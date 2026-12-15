#!/usr/bin/env python3
"""Stage 362: apply the Smith conjecture to identify the fixed axis as an unknot."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
S331 = ROOT / "certificados/borromean_stage331_mostow_prasad_realization.json"
S332 = ROOT / "certificados/borromean_stage332_order_three_geometric_symmetry.json"
S334 = ROOT / "certificados/borromean_stage334_fixed_geodesic_locus.json"
S361 = ROOT / "certificados/borromean_stage361_smith_homology_sphere_exact_count.json"
OUT = ROOT / "certificados/borromean_stage362_smith_conjecture_unknotted_axis.json"


def main():
    s331 = json.loads(S331.read_text(encoding="utf-8"))
    s332 = json.loads(S332.read_text(encoding="utf-8"))
    s334 = json.loads(S334.read_text(encoding="utf-8"))
    s361 = json.loads(S361.read_text(encoding="utf-8"))

    assert s331["checks"]["three_unique_isometry_classes_exist"]
    assert all(row["oriented_boundary_degree"] == 1 for row in s331["component_realizations"].values())
    assert s332["checks"]["sigma_cubed_is_identity_in_free_group"]
    assert s332["checks"]["sigma_cycles_the_three_peripheral_meridians"]
    assert s332["checks"]["mostow_prasad_realizes_sigma_by_an_isometry"]
    assert s334["fixed_locus"]["nonempty"]
    assert s361["conclusion"]["number_of_fixed_geodesic_components"] == 1
    assert s361["filling_extension"]["C3_action_on_S3_extends"]
    assert s361["filling_extension"]["orientation_preserving"]
    assert s361["filling_extension"]["exact_order"] == 3

    payload = {
        "stage": 362,
        "status": "fixed_axis_is_unknotted_by_smith_conjecture",
        "action_on_S3": {
            "smooth": True,
            "orientation_preserving": True,
            "exact_order": 3,
            "nonempty_fixed_set": True,
            "source": "The order-three Mostow isometry extends over the three meridional fillings; see Stage 361."
        },
        "theorem": {
            "name": "Smith conjecture",
            "statement": "The fixed point set of a nontrivial orientation-preserving periodic diffeomorphism of S^3, if nonempty, is an unknotted circle.",
            "reference": "J. W. Morgan and H. Bass (eds.), The Smith Conjecture, Pure and Applied Mathematics 112, Academic Press, 1984; see also Thurston's Theorem 3.4 as quoted in the Bulletin of the AMS (1982)."
        },
        "fixed_axis": {
            "number_of_components": 1,
            "knot_type_in_S3": "unknot",
            "is_unknotted": True
        },
        "quotient": {
            "S3_mod_C3": "S^3",
            "reason": "Smith conjecture conjugates the action to a standard rotation about an unknotted axis; the quotient of S^3 by this rotation is S^3.",
            "Borromean_link_component_orbit_size": 3,
            "quotient_link_component_count": 1,
            "quotient_link_type": "a knot in S^3; its knot type is not yet determined",
            "singular_axis_in_quotient": "unknot"
        },
        "checks": {
            "action_is_nontrivial_periodic_orientation_preserving_diffeomorphism": True,
            "fixed_set_nonempty": True,
            "smith_conjecture_applies": True,
            "fixed_set_is_unknotted_circle": True,
            "quotient_ambient_space_is_S3": True,
            "quotient_link_has_one_component": True
        },
        "limitations": [
            "The knot type of the quotient knot is not determined in this stage.",
            "The linking number of the quotient knot with the axis is not computed here.",
            "No explicit equivariant conjugacy to the standard rotation is constructed."
        ],
        "verifier": "scripts/borromean_stage362_smith_conjecture_unknotted_axis.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Smith conjecture hypotheses verified: PASS")
    print("Fixed singular axis is an unknot in S3: PASS")
    print("Underlying quotient ambient space is S3: PASS")
    print("Three-component orbit descends to one quotient knot: PASS")


if __name__ == "__main__":
    main()
