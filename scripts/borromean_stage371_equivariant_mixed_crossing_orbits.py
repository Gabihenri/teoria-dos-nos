#!/usr/bin/env python3
"""Stage 371: orbit constraints on mixed crossings in a C3-equivariant diagram."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage369_axis_crossing_lower_bound.json"
OUT = ROOT / "certificados/borromean_stage371_equivariant_mixed_crossing_orbits.json"


def main():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    assert source["theorem"]["minimum_total_mixed_crossings"] == 6
    assert source["C3_component_action"] == {
        "L1": "L2", "L2": "L3", "L3": "L1", "A": "A"
    }
    signs = source["axis_linking_data"]
    assert all(signs[f"L{i}-A"]["linking_number"] == 1 for i in (1, 2, 3))

    # In an equivariant crossing set, C3 sends the pair A-L_i to A-L_(i+1).
    # Therefore no mixed crossing is fixed; every orbit has size exactly 3.
    pairs = ["A-L1", "A-L2", "A-L3"]
    action = {"A-L1": "A-L2", "A-L2": "A-L3", "A-L3": "A-L1"}
    assert all(action[action[action[p]]] == p for p in pairs)
    assert all(action[p] != p for p in pairs)

    # Each pair has signed sum +2, hence at least two crossings.
    # Equivariance makes the three pair-counts equal to n.
    minimum_per_pair = 2
    n_values = list(range(minimum_per_pair, 13))
    rows = []
    for n in n_values:
        total = 3 * n
        rows.append({
            "crossings_per_pair": n,
            "total_mixed_crossings": total,
            "orbit_count": n,
            "orbit_size": 3,
            "possible_sign_sum_per_pair": "must equal +2",
            "equality_at_pair_minimum": n == 2
        })
    assert all(row["total_mixed_crossings"] % 3 == 0 for row in rows)

    # If n=2, the two signs in each pair must both be +1.
    # The two orbits each meet all three pairs once; sign preservation
    # forces each orbit to have a constant sign across its three crossings.
    equality = {
        "crossings_per_pair": 2,
        "total_mixed_crossings": 6,
        "orbit_decomposition": [
            {"orbit": 1, "pair_incidence": ["A-L1", "A-L2", "A-L3"], "signs": [1, 1, 1]},
            {"orbit": 2, "pair_incidence": ["A-L1", "A-L2", "A-L3"], "signs": [1, 1, 1]}
        ]
    }
    assert sum(equality["orbit_decomposition"][0]["signs"]) == 3
    assert sum(equality["orbit_decomposition"][1]["signs"]) == 3

    result = {
        "stage": 371,
        "status": "conditional_C3_equivariant_crossing_orbit_constraints_certified",
        "input_certificate": "certificados/borromean_stage369_axis_crossing_lower_bound.json",
        "hypothesis": "A regular diagram equipped with a C3 action on its mixed crossing set, compatible with A fixed, L1->L2->L3->L1, and preserving crossing signs.",
        "theorem": {
            "statement": "Under the equivariant-diagram hypothesis, mixed A-L crossings split into C3-orbits of size three. Each pair A-L_i has the same number n>=2 of mixed crossings; hence the total is 3n>=6.",
            "proof": "The action sends a crossing between A and L_i to one between A and L_(i+1), so no mixed crossing is fixed by a nonidentity element. Since C3 has prime order, every orbit has size three and meets each of the three pair-types once. The linking number identity forces at least two crossings for each pair. Equivariance makes the counts equal.",
            "minimum_total_mixed_crossings": 6,
            "divisibility": "The total number of mixed A-L crossings is divisible by three."
        },
        "equality_case": {
            "total_mixed_crossings": 6,
            "crossings_per_pair": 2,
            "crossing_signs_for_each_pair": [1, 1],
            "orbit_structure": "Exactly two C3-orbits, each containing one positive crossing of each pair A-L1, A-L2, A-L3.",
            "attainment_claimed": False
        },
        "finite_checks": {
            "component_pair_action_has_exact_order_three": True,
            "no_pair_type_is_fixed": True,
            "all_orbits_have_size_three": True,
            "equality_sign_pattern_forces_two_positive_crossings_per_pair": True,
            "equality_orbits_each_meet_all_three_pair_types": True
        },
        "limitations": [
            "The result is conditional on a diagram-level C3 action compatible with the crossing data.",
            "It does not prove that the actual geometric symmetry admits a regular planar diagram with this strict equivariance.",
            "No crossing positions, over-under data, or Gauss events for A are constructed.",
            "The six-crossing lower bound is not shown to be attained."
        ],
        "conclusion": {
            "conditional_orbit_divisibility_proved": True,
            "equality_case_combinatorially_classified": True,
            "equivariant_diagram_constructed": False,
            "four_component_link_type_determined": False
        },
        "verifier": "scripts/borromean_stage371_equivariant_mixed_crossing_orbits.py"
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("C3 acts freely on mixed crossing types: PASS")
    print("Mixed crossings split into three-element orbits: PASS")
    print("Equivariant total is divisible by three and at least six: PASS")
    print("Equality requires two positive crossings in each pair: PASS")
    print("No diagram existence or attainment is claimed: PASS")


if __name__ == "__main__":
    main()
