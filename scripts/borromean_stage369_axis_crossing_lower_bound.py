#!/usr/bin/env python3
"""Stage 369: symmetry-forced lower bound on axis/link mixed crossings."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
S366 = json.loads((ROOT / "certificados/borromean_stage366_equivariant_linking_matrix.json").read_text())
S368 = json.loads((ROOT / "certificados/borromean_stage368_signed_gauss_code.json").read_text())
OUT = ROOT / "certificados/borromean_stage369_axis_crossing_lower_bound.json"


def main():
    order = S366["component_order"]
    L = S366["linking_matrix"]
    assert order == ["L1", "L2", "L3", "A"]
    assert L == [
        [0,0,0,1],
        [0,0,0,1],
        [0,0,0,1],
        [1,1,1,0],
    ]
    signs = S368["crossing_signs"]
    assert [signs[f"C{i}"] for i in range(1,7)] == [-1,-1,-1,1,1,1]

    # C3 sends L1->L2->L3->L1 and fixes A.
    component_perm = {"L1":"L2", "L2":"L3", "L3":"L1", "A":"A"}
    assert all(component_perm[component_perm[x]] == ({"L1":"L3","L2":"L1","L3":"L2","A":"A"}[x]) for x in order)
    assert all(component_perm[component_perm[component_perm[x]]] == x for x in order)

    # Stage 295/332 crossing action; the signed Gauss signs are invariant.
    crossing_perm = {"C1":"C2","C2":"C3","C3":"C1","C4":"C5","C5":"C6","C6":"C4"}
    assert all(crossing_perm[crossing_perm[crossing_perm[x]]] == x for x in crossing_perm)
    assert all(signs[x] == signs[crossing_perm[x]] for x in crossing_perm)

    per_pair = {}
    lower_total = 0
    for i, Li in enumerate(["L1","L2","L3"]):
        lk = L[i][3]
        assert lk == 1
        # In any regular oriented diagram, 2 lk is the signed sum of mixed crossings.
        # Each mixed crossing contributes +1 or -1, so |sum| <= number of crossings.
        lower = abs(2 * lk)
        lower_total += lower
        per_pair[Li + "-A"] = {
            "linking_number": lk,
            "required_signed_sum": 2 * lk,
            "minimum_mixed_crossings": lower,
            "equality_condition": "exactly two mixed crossings, both positive"
        }

    # Verify that the cyclic action carries each signed Gauss word to the next.
    words = S368["signed_gauss_words"]
    comp_action = {"component_1":"component_2", "component_2":"component_3", "component_3":"component_1"}
    for comp, target in comp_action.items():
        mapped = [{"crossing": crossing_perm[e["crossing"]], "encounter": e["encounter"], "sign": e["sign"]} for e in words[comp]]
        assert mapped == words[target]

    # Symmetry forces equal crossing counts in the three component pairs.
    assert len({v["minimum_mixed_crossings"] for v in per_pair.values()}) == 1
    assert lower_total == 6

    result = {
        "stage":369,
        "status":"exact_symmetry_and_crossing_lower_bound_certified",
        "component_order":order,
        "C3_component_action":component_perm,
        "C3_crossing_action":crossing_perm,
        "signed_borromean_crossing_data":signs,
        "axis_linking_data":per_pair,
        "theorem": {
            "statement":"Every regular oriented diagram of the four-component link with lk(A,Li)=+1 for i=1,2,3 has at least two mixed crossings between A and each Li, hence at least six mixed A-L crossings in total.",
            "proof":"For each pair, the algebraic sum of mixed crossing signs equals 2 lk(A,Li)=2. Since every crossing contributes either +1 or -1, at least two crossings are necessary. Sum over the three distinct pairs.",
            "minimum_total_mixed_crossings":6,
            "equality_condition":"For each pair (A,Li), exactly two mixed crossings occur and both have positive sign."
        },
        "equivariance": {
            "axis_fixed":True,
            "three_link_components_transitive":True,
            "crossing_orbits":[["C1","C2","C3"],["C4","C5","C6"]],
            "signed_crossing_code_preserved":True,
            "signed_gauss_words_equivariant":True,
            "axis_mixed_crossings_not_yet_encoded":True
        },
        "limitations":[
            "The bound is a diagrammatic lower bound, not a construction of a diagram attaining six mixed crossings.",
            "The six-crossing signed Gauss code from Stage 368 describes only L1 union L2 union L3.",
            "No positions, over/under data, signs, or Gauss events for A have been reconstructed.",
            "The linking matrix and symmetry do not determine the isotopy type of the four-component link."
        ],
        "conclusion":{
            "minimum_mixed_axis_link_crossings_proved":6,
            "attainment_proved":False,
            "four_component_signed_gauss_code_constructed":False,
            "four_component_link_type_determined":False
        },
        "verifier":"scripts/borromean_stage369_axis_crossing_lower_bound.py"
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("C3 component action has order three and fixes A: PASS")
    print("Signed Borromean crossing action preserves all six signs: PASS")
    print("Cyclic action preserves the signed Gauss words: PASS")
    print("Each lk(A,Li)=1 forces at least two mixed crossings: PASS")
    print("Total lower bound is six mixed A-L crossings: PASS")
    print("No attainment or isotopy type is claimed: PASS")


if __name__ == "__main__":
    main()
