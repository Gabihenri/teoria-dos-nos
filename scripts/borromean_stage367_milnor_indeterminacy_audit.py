#!/usr/bin/env python3
"""Stage 367: exact audit of Milnor-invariant indeterminacies for the 4-link."""
import json
from pathlib import Path
from math import gcd
from functools import reduce

ROOT = Path(__file__).resolve().parents[1]
S366 = ROOT / "certificados/borromean_stage366_equivariant_linking_matrix.json"
OUT = ROOT / "certificados/borromean_stage367_milnor_indeterminacy_audit.json"


def main():
    s = json.loads(S366.read_text(encoding="utf-8"))
    L = s["linking_matrix"]
    assert s["component_order"] == ["L1", "L2", "L3", "A"]
    assert L == [[0,0,0,1],[0,0,0,1],[0,0,0,1],[1,1,1,0]]

    # The 3-component Borromean sublink is algebraically split:
    borromean_pairwise = [abs(L[i][j]) for i,j in [(0,1),(0,2),(1,2)]]
    delta_123 = reduce(gcd, borromean_pairwise, 0)
    assert delta_123 == 0  # gcd(0,0,0)=0: integer-valued triple invariant.

    # Any triple involving A and two distinct L_i has pairwise linkings
    # (1,1,0), hence Milnor indeterminacy gcd = 1.
    triple_axis = {}
    for i,j in [(0,1),(0,2),(1,2)]:
        vals = [abs(L[i][j]), abs(L[i][3]), abs(L[j][3])]
        d = reduce(gcd, vals, 0)
        triple_axis[f"L{i+1}L{j+1}A"] = {"pairwise_linkings": vals, "indeterminacy_gcd": d, "quotient_group": "Z/1=0"}
        assert d == 1

    # For a length-four sequence with four distinct indices, the Milnor
    # indeterminacy includes all length-two invariants among its indices.
    # Since lk(A,Li)=1, the gcd is already 1, regardless of higher terms.
    four_distinct_gcd = reduce(gcd, [abs(L[i][j]) for i in range(4) for j in range(i+1,4)], 0)
    assert four_distinct_gcd == 1

    payload = {
        "stage": 367,
        "status": "milnor_indeterminacy_audit_certified",
        "component_order": ["L1","L2","L3","A"],
        "input_linking_matrix": L,
        "triple_invariant": {
            "indices": "123",
            "pairwise_linkings": borromean_pairwise,
            "indeterminacy_gcd": delta_123,
            "coefficient_domain": "Z",
            "known_sublink_value": "mu(123)=+/-1 (orientation/order convention); sign not fixed by the current unsigned Gauss data",
            "source": "Meilhan, Linking number and Milnor invariants, arXiv:1812.03319, Example 3.6"
        },
        "triples_involving_axis": triple_axis,
        "length_four_distinct_indices": {
            "indices": "123A",
            "pairwise_linkings_include": [1,1,1],
            "indeterminacy_gcd": four_distinct_gcd,
            "quotient_group": "Z/1=0",
            "interpretation": "The classical length-four Milnor residue involving all four distinct components is forced to be trivial as a residue modulo its indeterminacy; this does not assert that a based string-link coefficient is zero."
        },
        "limitations": [
            "No based four-component string-link presentation has been reconstructed.",
            "No Magnus expansion for the axis longitude is available.",
            "The vanishing residue modulo 1 is absence of a link invariant at this indeterminacy, not a computation of an integer lift.",
            "Repeated-index length-four invariants require separate convention and indeterminacy analysis."
        ],
        "conclusion": {
            "borromean_triple_invariant_integer_defined": True,
            "axis_triple_milnor_residues_trivial_mod_indeterminacy": True,
            "four_distinct_length_four_residue_trivial_mod_indeterminacy": True,
            "axis_milnor_integer_lift_computed": False,
            "four_component_link_type_computed": False
        },
        "verifier": "scripts/borromean_stage367_milnor_indeterminacy_audit.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Borromean triple invariant has zero pairwise indeterminacy: PASS")
    print("All axis triples have indeterminacy gcd 1: PASS")
    print("Four-distinct length-four indeterminacy gcd is 1: PASS")
    print("No unsupported integer lift is claimed: PASS")


if __name__ == "__main__":
    main()
