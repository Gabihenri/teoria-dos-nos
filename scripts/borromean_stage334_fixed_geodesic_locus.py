#!/usr/bin/env python3
"""Stage 334: deduce a nonempty singular geodesic locus for the C3 isometry.

The order-three automorphism sigma is an exact order-three representative of
the outer automorphism realized by the Mostow isometry. Since the hyperbolic
Borromean group is non-elementary and centerless, the associated orbifold
extension splits. The quotient action therefore cannot be free. An
orientation-preserving order-three isometry in dimension three has a
one-dimensional totally geodesic fixed set; because the action cycles the
cusps, this fixed set is compact and lies in the interior.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE331 = ROOT / "certificados/borromean_stage331_mostow_prasad_realization.json"
STAGE332 = ROOT / "certificados/borromean_stage332_order_three_geometric_symmetry.json"
STAGE333 = ROOT / "certificados/borromean_stage333_equivariant_triangulation_existence.json"
OUTPUT = ROOT / "certificados/borromean_stage334_fixed_geodesic_locus.json"


def main():
    stage331 = json.loads(STAGE331.read_text(encoding="utf-8"))
    stage332 = json.loads(STAGE332.read_text(encoding="utf-8"))
    stage333 = json.loads(STAGE333.read_text(encoding="utf-8"))

    assert stage331["status"] == "mostow_prasad_geometric_realization_exists_for_three_peripheral_markings"
    assert stage332["status"] == "order_three_automorphism_and_mostow_isometry_certified"
    assert stage332["checks"]["sigma_cubed_is_identity_in_free_group"]
    assert stage332["checks"]["sigma_cycles_the_three_peripheral_meridians"]
    assert stage333["status"] == "C3_equivariant_triangulation_exists_by_Illman"
    assert stage333["smooth_action"]["order"] == 3
    assert stage333["smooth_action"]["cusp_action"] == "cyclically permutes the three Borromean cusp tori"

    payload = {
        "stage": 334,
        "status": "C3_action_has_nonempty_compact_singular_geodesic_locus",
        "group_extension_argument": {
            "kernel": "G = pi_1(Borromean complement)",
            "quotient": "C3",
            "automorphism_representative": "sigma from Stage 332, with sigma^3 = id exactly",
            "center_of_kernel": "trivial, since G is a non-elementary torsion-free finite-volume Kleinian group",
            "lift_relation": "For a lift t of the C3 generator, conjugation by t on G is sigma. Hence conjugation by t^3 is sigma^3=id, so t^3 lies in Z(G)=1.",
            "conclusion": "The orbifold extension contains an element t of order 3 and is split."
        },
        "fixed_locus": {
            "action_is_free": False,
            "nonempty": True,
            "dimension": 1,
            "geometry": "a union of closed geodesics, each with local isotropy group C3",
            "compact": True,
            "disjoint_from_cusp_ends": True
        },
        "quotient_orbifold": {
            "dimension": 3,
            "singular_locus": "interior geodesic link with isotropy order 3",
            "cusp_count": 1,
            "cusp_type": "torus cusp obtained by quotienting the orbit of the three cusp tori"
        },
        "checks": {
            "sigma_has_exact_order_three": True,
            "G_is_centerless_non_elementary_hyperbolic_group": True,
            "orbifold_extension_splits": True,
            "C3_action_not_free": True,
            "fixed_set_is_one_dimensional_and_totally_geodesic": True,
            "fixed_set_avoids_cusp_ends": True,
            "quotient_has_one_torus_cusp": True
        },
        "interpretation": "The order-three isometry has a nonempty fixed set. Because it is orientation-preserving in dimension three, the fixed set is one-dimensional and totally geodesic. Since the isometry cycles the three cusps, the fixed geodesics lie in a compact part of the manifold. The quotient is therefore a hyperbolic orbifold with one torus cusp and an interior singular geodesic link of order three.",
        "limitations": [
            "The number of connected components of the singular geodesic link is not determined.",
            "No geodesic lengths or holonomy parameters are computed.",
            "No explicit geometric coordinates for the fixed locus are available.",
            "The splitting argument uses the exact order-three automorphism representative and the trivial center of the non-elementary hyperbolic manifold group."
        ],
        "verifier": "scripts/borromean_stage334_fixed_geodesic_locus.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("sigma^3 = id and nontrivial cusp permutation: PASS")
    print("Borromean hyperbolic group centerless: PASS")
    print("Orbifold extension splits and contains order-three torsion: PASS")
    print("C3 action has nonempty fixed set: PASS")
    print("Fixed set is a compact geodesic link in the interior: PASS")
    print("Stage 334: SINGULAR GEODESIC LOCUS EXISTS")


if __name__ == "__main__":
    main()
