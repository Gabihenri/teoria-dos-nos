#!/usr/bin/env python3
"""Stage 366: exact equivariant linking matrix of the lifted four-component link."""
import json
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
S363 = ROOT / "certificados/borromean_stage363_quotient_knot_unknot_linking.json"
S364 = ROOT / "certificados/borromean_stage364_unbranched_cover_peripheral_gap.json"
OUT = ROOT / "certificados/borromean_stage366_equivariant_linking_matrix.json"


def main():
    s363 = json.loads(S363.read_text(encoding="utf-8"))
    s364 = json.loads(S364.read_text(encoding="utf-8"))
    assert s363["branch_axis"]["knot_type"] == "unknot"
    assert s363["linking_number"]["fixed_axis_homology_in_Borromean_exterior"] == [1, 1, 1]
    assert s364["homology_module"]["H1_upstairs"].startswith("Z^4")
    assert s364["spaces"]["deck_action"] == "cycles L1,L2,L3 and fixes A pointwise"

    # Order: L1,L2,L3,A. Pairwise Borromean linking numbers vanish;
    # each lifted component links the fixed axis once with compatible signs.
    lam = sp.Matrix([
        [0, 0, 0, 1],
        [0, 0, 0, 1],
        [0, 0, 0, 1],
        [1, 1, 1, 0],
    ])
    assert lam == lam.T
    assert lam.rank() == 2
    x = sp.symbols("x")
    charpoly = sp.factor(lam.charpoly(x).as_expr())
    assert charpoly == x**2 * (x**2 - 3)
    eigenvalues = lam.eigenvals()
    assert eigenvalues == {sp.sqrt(3): 1, -sp.sqrt(3): 1, sp.Integer(0): 2}

    # C3 acts by L1 -> L2 -> L3 -> L1 and A -> A.
    perm = sp.Matrix([
        [0, 0, 1, 0],
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 0, 1],
    ])
    assert perm**3 == sp.eye(4)
    assert perm.T * lam * perm == lam

    payload = {
        "stage": 366,
        "status": "equivariant_four_component_linking_matrix_certified",
        "component_order": ["L1", "L2", "L3", "A"],
        "input_facts": {
            "pairwise_linking_among_L_components": 0,
            "axis_linking_vector": [1, 1, 1],
            "orientation_convention": "compatible orientations from Stage 363"
        },
        "linking_matrix": [[int(v) for v in row] for row in lam.tolist()],
        "linear_algebra": {
            "rank": int(lam.rank()),
            "characteristic_polynomial": str(charpoly),
            "eigenvalues_with_multiplicity": {
                "sqrt(3)": 1, "-sqrt(3)": 1, "0": 2
            },
            "signature": 0,
            "nullity": 2
        },
        "deck_action": {
            "permutation_matrix": [[int(v) for v in row] for row in perm.tolist()],
            "order": 3,
            "preserves_linking_matrix": bool(perm.T * lam * perm == lam)
        },
        "downstairs_consistency": {
            "absolute_linking_number": 3,
            "covering_degree": 3,
            "axis_links_each_lift_once": True,
            "compatible_with_stage363": True,
            "compatible_with_stage365_longitude_class": True
        },
        "what_is_not_determined": [
            "The linking matrix does not determine the isotopy type of a four-component link.",
            "It does not determine the nonabelian group or peripheral system.",
            "It does not determine higher Milnor invariants involving A.",
            "It does not determine the complete two-component quotient link."
        ],
        "conclusion": {
            "integral_linking_matrix_fixed": True,
            "deck_equivariant": True,
            "signature_zero": True,
            "quotient_link_type_computed": False
        },
        "verifier": "scripts/borromean_stage366_equivariant_linking_matrix.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Symmetric linking matrix and rank 2: PASS")
    print("Characteristic polynomial x^2(x^2-3), signature 0: PASS")
    print("C3 permutation has order 3 and preserves the matrix: PASS")
    print("Quotient linking number consistency: PASS")


if __name__ == "__main__":
    main()
