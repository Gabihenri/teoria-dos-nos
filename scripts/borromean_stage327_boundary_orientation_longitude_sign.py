#!/usr/bin/env python3
"""Stage 327: compare cusp orientation with positive meridian/longitude signs.

This is a local orientation calculation. It determines the sign required for
an orientation-preserving map from the oriented knot-strand cusp to the
boundary of an oriented link exterior, assuming the diagram longitude follows
the oriented component. It does not construct the global marked map.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CUP = ROOT / "certificados/borromean_stage325_peripheral_cup_pairing.json"
AMBIENT = ROOT / "certificados/borromean_stage326_ambient_to_cusp_orientation.json"
PERIPHERAL = ROOT / "certificados/borromean_stage323_preferred_longitude_orientation.json"
LOCAL = ROOT / "certificados/borromean_local_3d_wirtinger_stage294.json"
OUTPUT = ROOT / "certificados/borromean_stage327_boundary_orientation_longitude_sign.json"


def main():
    cup = json.loads(CUP.read_text(encoding="utf-8"))
    ambient = json.loads(AMBIENT.read_text(encoding="utf-8"))
    peripheral = json.loads(PERIPHERAL.read_text(encoding="utf-8"))
    local = json.loads(LOCAL.read_text(encoding="utf-8"))

    cup_matrix = cup["alexander_whitney_cup_product_matrix"]
    assert cup_matrix == [[0, 1], [-1, 0]]
    assert ambient["status"] == "ambient_tetrahedron_orientation_induces_cusp_orientation"
    assert ambient["cusp_surface"]["constant_alignment_sign"] == 1
    assert peripheral["checks"]["all_three_exact_inverse_equalities"]
    assert local["conventions"]["ambient_orientation"] == "dx wedge dy wedge dz"
    assert "boundary of a normal disk" in local["conventions"]["positive_meridian"]

    # Local oriented tubular coordinates:
    # ambient orientation (e_r,e_theta,e_z) is positive;
    # tangent t=e_z; disk orientation (e_x,e_y) is positive;
    # positive meridian is +e_theta; preferred longitude follows +e_z.
    # For the exterior r>=1, outward normal at the inner boundary is -e_r.
    # (-e_r, e_z, e_theta) is positively oriented, so (lambda,mu) is a
    # positive boundary basis and (mu,lambda) is negative.
    source_basis_orientation = cup_matrix[0][1]  # +1 in (mu_s,lambda_s)
    target_preferred_basis_orientation = -1     # (positive mu, oriented lambda)
    target_basis_after_longitude_inverse = -target_preferred_basis_orientation

    # Matrix columns are images of source basis vectors in target coordinates.
    preserve_mu_reverse_lambda = [[1, 0], [0, -1]]
    preserve_both = [[1, 0], [0, 1]]

    def degree(matrix, target_basis_sign):
        determinant = (
            matrix[0][0] * matrix[1][1]
            - matrix[0][1] * matrix[1][0]
        )
        return determinant * target_basis_sign * source_basis_orientation

    degree_inverse_longitude = degree(
        preserve_mu_reverse_lambda, target_preferred_basis_orientation
    )
    degree_same_longitude = degree(
        preserve_both, target_preferred_basis_orientation
    )
    assert degree_inverse_longitude == 1
    assert degree_same_longitude == -1
    assert target_basis_after_longitude_inverse == 1

    payload = {
        "stage": 327,
        "status": "inverse_longitude_sign_is_required_for_orientation_preserving_peripheral_map",
        "conventions": {
            "ambient_orientation": "dx wedge dy wedge dz",
            "positive_meridian": "boundary orientation of normal disk D with (tangent, D) equal to ambient orientation",
            "longitude": "oriented parallel following the oriented component",
            "exterior_boundary_orientation": "outward normal first; at the inner boundary of the exterior the outward normal points into the removed tubular neighborhood"
        },
        "orientation_signs": {
            "source_cusp_basis_mu_lambda": source_basis_orientation,
            "target_basis_positive_meridian_preferred_longitude": target_preferred_basis_orientation,
            "target_basis_positive_meridian_inverse_longitude": target_basis_after_longitude_inverse
        },
        "candidate_maps": {
            "meridian_fixed_longitude_inverted": {
                "matrix_in_target_coordinates": preserve_mu_reverse_lambda,
                "oriented_surface_degree": degree_inverse_longitude,
                "interpretation": "orientation-preserving"
            },
            "meridian_fixed_longitude_preserved": {
                "matrix_in_target_coordinates": preserve_both,
                "oriented_surface_degree": degree_same_longitude,
                "interpretation": "orientation-reversing"
            }
        },
        "checks": {
            "stage325_cusp_basis_orientation_is_positive": True,
            "exterior_boundary_basis_mu_lambda_is_negative": True,
            "inverting_preferred_longitude_restores_positive_basis": True,
            "inverse_longitude_map_has_degree_plus_one": True,
            "same_longitude_map_has_degree_minus_one": True,
            "stage323_inverse_word_relation_used": True
        },
        "interpretation": "The inverse-longitude relation found in Stage 323 is exactly the sign needed for an orientation-preserving peripheral map that keeps the positive meridian fixed, under the stated local convention. The earlier Stage 324 obstruction concerned self-automorphisms of the source cusp and does not obstruct a map to a target basis whose (positive meridian, oriented preferred longitude) order has the opposite boundary orientation.",
        "limitations": [
            "The longitude direction is assumed to follow the oriented component in the diagram.",
            "The local sign calculation does not construct an ambient map or a based peripheral isomorphism.",
            "The knot-strand cusp is still not identified with a named component m1,m2,m3.",
            "The global orientation of the triangulation was fixed by choosing tetrahedron 0 orientation +1; matching that global choice to the diagram still requires a marked geometric comparison."
        ],
        "verifier": "scripts/borromean_stage327_boundary_orientation_longitude_sign.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Source cusp basis orientation sign:", source_basis_orientation)
    print("Target (positive mu, preferred lambda) sign:", target_preferred_basis_orientation)
    print("Map fixing mu and inverting longitude degree:", degree_inverse_longitude)
    print("Map fixing mu and preserving longitude degree:", degree_same_longitude)
    print("Stage 327: INVERSE LONGITUDE IS THE ORIENTATION-PRESERVING SIGN")


if __name__ == "__main__":
    main()
