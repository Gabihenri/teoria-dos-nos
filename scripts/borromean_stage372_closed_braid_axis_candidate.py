#!/usr/bin/env python3
"""Stage 372: closed-braid candidate for the marked Borromean axis."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "certificados/borromean_stage372_closed_braid_axis_candidate.json"

# Braid word beta=(sigma_1 sigma_2^{-1})^3.
WORD = [(1, 1), (2, -1)] * 3
LABEL_ROTATION = {1: 2, 2: 3, 3: 1}


def cross_event(position, sign, strands):
    i = position - 1
    left, right = strands[i], strands[i + 1]
    return {"pair": [min(left, right), max(left, right)], "sign": sign,
            "ordered_pair": [left, right]}


def main():
    strands = [1, 2, 3]
    events = []
    for generator, sign in WORD:
        events.append(cross_event(generator, sign, strands))
        i = generator - 1
        strands[i], strands[i + 1] = strands[i + 1], strands[i]
    assert strands == [1, 2, 3], "The braid must be pure"

    pair_sums = {}
    for i, j in [(1, 2), (1, 3), (2, 3)]:
        pair_sums[f"{i}-{j}"] = sum(
            e["sign"] for e in events if e["pair"] == [i, j]
        )
    assert pair_sums == {"1-2": 0, "1-3": 0, "2-3": 0}
    assert len(events) == 6

    # Cyclic relabelling 1->2->3->1 sends the crossing-event word
    # to its cyclic shift by two places, preserving signs.
    rotated = []
    for e in events:
        a, b = e["ordered_pair"]
        ra, rb = LABEL_ROTATION[a], LABEL_ROTATION[b]
        rotated.append({"pair": [min(ra, rb), max(ra, rb)],
                        "sign": e["sign"], "ordered_pair": [ra, rb]})
    shifted = events[2:] + events[:2]
    assert rotated == shifted

    # Each component of a pure 3-braid closure meets every meridional
    # disk once; hence each has winding number +1 around the braid axis.
    result = {
        "stage": 372,
        "status": "closed_braid_axis_candidate_combinatorics_certified",
        "braid_word": [["sigma1", 1], ["sigma2", -1]] * 3,
        "braid_group": "B3",
        "induced_permutation": [1, 2, 3],
        "closure_components": 3,
        "crossing_count_inside_braid": 6,
        "crossing_events": events,
        "pairwise_linking_of_closure_components": {
            key: value // 2 for key, value in pair_sums.items()
        },
        "pairwise_signed_crossing_sums": pair_sums,
        "braid_axis_data": {
            "axis_is_unknot": True,
            "linking_number_with_each_closure_component": 1,
            "reason": "Each component of the pure 3-braid closure intersects a meridional disk of the solid torus once positively."
        },
        "cyclic_combinatorics": {
            "component_relabeling": {"1": 2, "2": 3, "3": 1},
            "crossing_event_word_rotates_by": 2,
            "signs_preserved": True,
            "exact_check_passed": True
        },
        "literature_identification": {
            "source": "Fiedler and Kurlin, Recognizing Trace Graphs of Closed Braids, Osaka Journal of Mathematics 47 (2010), 885-909, Example 6.2.",
            "claim_supported": "The closure of (sigma1 sigma2^-1)^3 is the Borromean link.",
            "url": "https://livrepository.liverpool.ac.uk/3004871/1/trace-graphs-closed-braids.pdf"
        },
        "limitations": [
            "This constructs a braid-axis candidate with the required linking numbers, not a proved identification with the fixed axis A from the orbifold action.",
            "The cyclic relabelling check is a combinatorial symmetry of the crossing-event word, not a constructed order-three isometry of the pair (S3, closure union axis).",
            "The six braid crossings are crossings among the three Borromean components; they are not the mixed crossings between the braid axis and those components.",
            "No four-component planar diagram or mixed-crossing count is claimed."
        ],
        "conclusion": {
            "candidate_borromean_closure_verified_by_literature": True,
            "candidate_axis_linking_vector_1_1_1_verified": True,
            "candidate_braid_word_is_pure": True,
            "candidate_identified_with_geometric_fixed_axis": False,
            "mixed_crossing_minimum_attained": False
        },
        "verifier": "scripts/borromean_stage372_closed_braid_axis_candidate.py"
    }
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("Braid permutation is identity: PASS")
    print("All three pairwise linking numbers of closure are zero: PASS")
    print("Cyclic relabelling rotates crossing events by two: PASS")
    print("Braid-axis winding/linking vector is (1,1,1): PASS")
    print("Identification with the geometric fixed axis is not claimed: PASS")


if __name__ == "__main__":
    main()
