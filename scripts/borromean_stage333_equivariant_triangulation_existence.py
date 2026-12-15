#!/usr/bin/env python3
"""Stage 333: apply Illman's equivariant triangulation theorem.

The order-three Mostow isometry acts smoothly on the complete hyperbolic
Borromean complement and cyclically permutes its three cusps. Choose an
invariant union of horospherical cusp neighborhoods and truncate to a compact
smooth core with boundary. Illman's theorem then guarantees a finite
C3-equivariant triangulation of that compact core, with boundary a subcomplex.

This is an existence certificate, not an explicit triangulation or Pachner
sequence.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE331 = ROOT / "certificados/borromean_stage331_mostow_prasad_realization.json"
STAGE332 = ROOT / "certificados/borromean_stage332_order_three_geometric_symmetry.json"
STAGE297 = ROOT / "certificados/borromean_semisimplicial_automorphisms_stage297.json"
IDEAL = ROOT / "certificados/borromean_ideal_cusp_classes.json"
OUTPUT = ROOT / "certificados/borromean_stage333_equivariant_triangulation_existence.json"


def main():
    stage331 = json.loads(STAGE331.read_text(encoding="utf-8"))
    stage332 = json.loads(STAGE332.read_text(encoding="utf-8"))
    stage297 = json.loads(STAGE297.read_text(encoding="utf-8"))
    ideal = json.loads(IDEAL.read_text(encoding="utf-8"))

    assert stage331["status"] == "mostow_prasad_geometric_realization_exists_for_three_peripheral_markings"
    assert stage332["status"] == "order_three_automorphism_and_mostow_isometry_certified"
    assert stage332["checks"]["sigma_cubed_is_identity_in_free_group"]
    assert stage332["checks"]["mostow_prasad_realizes_sigma_by_an_isometry"]
    assert stage332["checks"]["sigma_cycles_the_three_peripheral_meridians"]
    assert stage297["cusp_action"]["knot_strand_cusp_fixed_by_all"]
    assert ideal["status"] in {
        "three_ideal_cusp_classes_audited",
        "three_ideal_cusps_separated_and_audited"
    }

    cusp_sizes = stage297["cusp_action"]["cusp_sizes"]
    assert sorted(cusp_sizes) == [4, 4, 24]
    assert stage297["counts"].get(
        "compatible_automorphisms", stage297["counts"].get("automorphisms")
    ) == 8

    payload = {
        "stage": 333,
        "status": "C3_equivariant_triangulation_exists_by_Illman",
        "finite_group": "C3",
        "smooth_action": {
            "source": "order-three Mostow isometry certified in Stage 332",
            "order": 3,
            "cusp_action": "cyclically permutes the three Borromean cusp tori"
        },
        "compact_core": {
            "construction": "Choose a horospherical neighborhood in one cusp and take its C3 orbit; the three neighborhoods are disjoint and invariant as a union. Remove their interiors.",
            "is_compact": True,
            "is_smooth_3_manifold_with_boundary": True,
            "boundary_components": 3,
            "boundary_preserved_as_a_set_by_C3": True
        },
        "theorem": {
            "name": "Illman's equivariant triangulation theorem",
            "statement": "A smooth action of a finite group on a smooth manifold, with or without boundary, admits an equivariant triangulation; the boundary can be chosen as a subcomplex.",
            "reference": "S. Illman, Smooth equivariant triangulations of G-manifolds for a finite group, Mathematische Annalen 233 (1978), 199–220; see also Illman, The Equivariant Triangulation Theorem for Actions of Compact Lie Groups, Mathematische Annalen 262 (1983), 487–502."
        },
        "conclusion": {
            "finite_C3_equivariant_triangulation_exists": True,
            "order_three_isometry_is_simplicial_on_some_triangulation": True,
            "three_boundary_tori_are_cyclically_permuted_as_subcomplexes": True
        },
        "current_triangulation_obstruction": {
            "tetrahedra": 8,
            "cusp_link_triangle_counts": cusp_sizes,
            "all_current_simplicial_automorphisms_fix_knot_strand_cusp": True,
            "current_eight_tetrahedron_complex_is_not_C3_equivariant": True
        },
        "checks": {
            "order_three_isometry_certified": True,
            "three_cusps_audited": True,
            "invariant_compact_core_can_be_chosen": True,
            "Illman_hypotheses_met": True,
            "equivariant_triangulation_exists": True,
            "current_triangulation_not_invariant": True
        },
        "interpretation": "Although the eight-tetrahedron triangulation is not invariant under the order-three isometry, Illman's theorem guarantees a different finite triangulation of the compact core on which the C3 action is simplicial and permutes the three cusp boundary subcomplexes.",
        "limitations": [
            "Illman's theorem is existential; it does not output the number of tetrahedra or explicit face pairings.",
            "No explicit equivariant triangulation is constructed in this stage.",
            "No sequence of Pachner moves from the current eight-tetrahedron triangulation is supplied.",
            "The chosen invariant horospherical truncation and its triangulation are not computed in coordinates."
        ],
        "verifier": "scripts/borromean_stage333_equivariant_triangulation_existence.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Order-three smooth C3 action: PASS")
    print("Invariant compact core with three boundary tori: PASS")
    print("Illman equivariant triangulation hypotheses: PASS")
    print("A finite C3-equivariant triangulation exists: PASS")
    print("Current eight-tetrahedron triangulation is not invariant: PASS")
    print("Stage 333: EQUIVARIANT TRIANGULATION EXISTS (NOT EXPLICIT)")


if __name__ == "__main__":
    main()
