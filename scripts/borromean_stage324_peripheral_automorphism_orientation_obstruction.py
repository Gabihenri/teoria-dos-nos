#!/usr/bin/env python3
"""Stage 324: test whether triangulation automorphisms fix mu and reverse lambda.

Stage 298 classified the combinatorial automorphism group of the specified
eight-tetrahedron face-pairing complex and its action on H1 of the knot-strand
cusp. Here we combine that action with the Stage 323 longitude inversion.
The conclusion is strictly homological and restricted to this automorphism
group; it is not a classification of all ambient homeomorphisms.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUTOMORPHISMS = ROOT / "certificados/borromean_semisimplicial_automorphism_group_stage298.json"
ORIENTATION = ROOT / "certificados/borromean_stage323_preferred_longitude_orientation.json"
OUTPUT = ROOT / "certificados/borromean_stage324_peripheral_automorphism_orientation.json"

I = ((1, 0), (0, 1))
NEG_I = ((-1, 0), (0, -1))
MU_FIXED_LAMBDA_REVERSED = ((1, 0), (0, -1))


def main():
    auto = json.loads(AUTOMORPHISMS.read_text(encoding="utf-8"))
    orientation = json.loads(ORIENTATION.read_text(encoding="utf-8"))

    assert auto["group"]["order"] == 8
    group_type = auto["group"].get("abstract_type", auto["group"].get("identified_group", ""))
    assert "D8" in group_type
    action = auto["peripheral_action"]
    raw_matrices = action.get("target_matrices", action.get("image_matrices"))
    matrices = {
        tuple(tuple(row) for row in matrix)
        for matrix in raw_matrices
    }
    assert matrices == {I, NEG_I}
    assert orientation["status"] == "PREFERRED_LONGITUDE_ORIENTATION_REVERSED_RELATION_CERTIFIED"
    assert orientation["checks"]["all_three_exact_inverse_equalities"]

    # A map fixing the positive meridian class must send (1,0) to (1,0).
    fixes_mu = [m for m in matrices if (m[0][0], m[1][0]) == (1, 0)]
    assert fixes_mu == [I]
    # The only matrix that reverses longitude while preserving meridian is
    # diag(1,-1), and it is not induced by any automorphism in the classified group.
    assert MU_FIXED_LAMBDA_REVERSED not in matrices
    # The nontrivial action -I reverses both peripheral classes simultaneously.
    assert tuple(-x for x in NEG_I[0]) == (1, 0)
    assert tuple(-x for x in NEG_I[1]) == (0, 1)

    payload = {
        "stage": 324,
        "status": "NO_CLASSIFIED_COMBINATORIAL_AUTOMORPHISM_FIXES_MERIDIAN_AND_REVERSES_LONGITUDE",
        "automorphism_group": {
            "abstract_type": "D8",
            "order": 8,
            "source_certificate": "certificados/borromean_semisimplicial_automorphism_group_stage298.json"
        },
        "peripheral_basis": ["mu_s", "lambda_s"],
        "induced_H1_matrices": [
            [[1, 0], [0, 1]],
            [[-1, 0], [0, -1]]
        ],
        "stage323_orientation_relation": "lambda_cusp = lambda_Meilhan^{-1} for each cyclic component label",
        "checks": {
            "automorphism_group_order_8": True,
            "peripheral_action_exactly_plus_or_minus_identity": True,
            "identity_is_only_action_fixing_positive_meridian_class": True,
            "no_action_matrix_diag_1_minus_1": True,
            "nontrivial_peripheral_action_reverses_both_mu_and_lambda": True
        },
        "conclusion": "Within the classified combinatorial automorphism group, an automorphism cannot preserve the positive meridian class and reverse only the longitude class. The available nontrivial peripheral action reverses both classes simultaneously. Thus the Stage 323 longitude-orientation discrepancy cannot be removed by a combinatorial automorphism while keeping the positive meridian fixed.",
        "limitations": [
            "The action is computed on H1 of the cusp torus, not on based peripheral words in pi1.",
            "This excludes only the eight combinatorial automorphisms of the specified face-pairing complex, not all homeomorphisms or all possible marked maps.",
            "No component label m1,m2,m3 is selected.",
            "The result does not show that an orientation-compatible marked map does not exist; it shows that this particular automorphism group cannot supply the required sign change while fixing mu."
        ],
        "verifier": "scripts/borromean_stage324_peripheral_automorphism_orientation_obstruction.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Automorphism group D8 of order 8: PASS")
    print("Peripheral H1 action is exactly {I,-I}: PASS")
    print("Only I fixes the positive meridian class: PASS")
    print("No automorphism acts by diag(1,-1): PASS")
    print("The nontrivial action reverses both meridian and longitude: PASS")
    print("Stage 324: HOMOLOGICAL SIGN OBSTRUCTION WITHIN COMBINATORIAL AUTOMORPHISMS")


if __name__ == "__main__":
    main()
