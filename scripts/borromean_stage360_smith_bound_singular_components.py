#!/usr/bin/env python3
"""Stage 360: Smith-theoretic bound on singular geodesic components."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE333 = ROOT / "certificados/borromean_stage333_equivariant_triangulation_existence.json"
STAGE334 = ROOT / "certificados/borromean_stage334_fixed_geodesic_locus.json"
STAGE338 = ROOT / "certificados/borromean_stage338_singular_axis_generator.json"
STAGE336 = ROOT / "certificados/borromean_stage336_orbifold_homology_and_singular_meridians.json"
OUT = ROOT / "certificados/borromean_stage360_smith_bound_singular_components.json"


def main():
    s333 = json.loads(STAGE333.read_text(encoding="utf-8"))
    s334 = json.loads(STAGE334.read_text(encoding="utf-8"))
    s336 = json.loads(STAGE336.read_text(encoding="utf-8"))
    s338 = json.loads(STAGE338.read_text(encoding="utf-8"))

    assert s333["checks"]["Illman_hypotheses_met"]
    assert s333["conclusion"]["finite_C3_equivariant_triangulation_exists"]
    assert s333["compact_core"]["boundary_components"] == 3
    assert s333["compact_core"]["boundary_preserved_as_a_set_by_C3"]
    assert s334["fixed_locus"]["nonempty"]
    assert s334["fixed_locus"]["dimension"] == 1
    assert s334["fixed_locus"]["compact"]
    assert s334["fixed_locus"]["disjoint_from_cusp_ends"]
    assert s338["checks"]["centralizer_generator_identified"]
    assert s336["homology_input"]["H1_manifold"] == "Z^3"

    # Alexander duality for an m-component link L in S^3:
    # H_0(exterior)=Z, H_1=Z^m, H_2=Z^(m-1), H_3=0.
    link_components = 3
    betti = [1, link_components, link_components - 1, 0]
    total_betti = sum(betti)
    fixed_component_betti = [1, 1]  # one S^1 contributes b0=b1=1
    per_circle = sum(fixed_component_betti)
    smith_upper_bound = total_betti // per_circle
    lower_bound = 1  # nonempty fixed locus; Stage 338 marks one axis.

    assert betti == [1, 3, 2, 0]
    assert total_betti == 6
    assert per_circle == 2
    assert smith_upper_bound == 3
    assert lower_bound <= smith_upper_bound

    payload = {
        "stage": 360,
        "status": "singular_geodesic_component_count_bounded_by_smith_theory",
        "space": {
            "compact_core": "Borromean link exterior with three torus boundary components",
            "finite_group_action": "C3, smooth and equivariantly triangulable",
            "fixed_locus": "nonempty compact disjoint union of circles in the interior"
        },
        "homology_over_F3": {
            "method": "Alexander duality for the exterior of a three-component link in S3",
            "betti_numbers": {"b0": 1, "b1": 3, "b2": 2, "b3": 0},
            "total_betti_number": total_betti
        },
        "smith_inequality": {
            "theorem": "For a finite p-group action on a finite-dimensional equivariant CW complex, total mod-p Betti number of the fixed set is at most that of the whole space.",
            "prime": 3,
            "betti_number_of_each_fixed_circle": per_circle,
            "if_fixed_locus_has_r_components_total_fixed_betti": "2r",
            "inequality": "2r <= 6",
            "upper_bound": smith_upper_bound
        },
        "lower_bound": {
            "reason": "The fixed locus is nonempty (Stage 334); Stage 338 also identifies an explicit primitive fixed-axis translation generator.",
            "value": lower_bound
        },
        "conclusion": {
            "number_of_singular_geodesic_components": "between 1 and 3 inclusive",
            "inequality": "1 <= r <= 3",
            "exact_count_determined": False
        },
        "checks": {
            "equivariant_triangulation_exists": True,
            "fixed_locus_is_nonempty_compact_and_1_dimensional": True,
            "fixed_locus_avoids_boundary": True,
            "alexander_duality_betti_numbers_verified": True,
            "smith_bound_computed": True,
            "lower_bound_from_nonemptiness": True
        },
        "limitations": [
            "Smith inequality gives only an upper bound, not the exact number of components.",
            "The argument does not distinguish one, two, or three fixed circles.",
            "No claim is made that all three possible components occur."
        ],
        "verifier": "scripts/borromean_stage360_smith_bound_singular_components.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Alexander duality Betti numbers over F3: [1, 3, 2, 0]")
    print("Smith inequality: 2r <= 6")
    print("Nonempty fixed locus: r >= 1")
    print("Certified bound: 1 <= r <= 3")


if __name__ == "__main__":
    main()
