#!/usr/bin/env python3
"""AH.7.450: test edge-exchange pairing of reclassified pairs by common companion edge."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "ah7450_ah7446", HERE / "verify_stage583cz3ah7_446_pair_class_transitions.py"
)
AH446 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(AH446)

EDGE_01 = (0, 1)
EDGE_23 = (2, 3)

def edge(value):
    return tuple(sorted(map(int, value)))

def verify():
    result = AH446.verify()
    selected = {edge(e) for e in result["selected_tree"]}
    alternative = {edge(e) for e in result["alternative_tree"]}
    if selected ^ alternative != {EDGE_01, EDGE_23}:
        raise AssertionError("unexpected primary-tree exchange")

    left, right = {}, {}
    unchanged_special = []
    for row in result["pair_records"]:
        pair = tuple(sorted(edge(e) for e in row["edges"]))
        present = set(pair) & {EDGE_01, EDGE_23}
        if present == {EDGE_01, EDGE_23}:
            unchanged_special.append(row)
            continue
        if present == {EDGE_01} and row["class_changed"]:
            companion = next(e for e in pair if e != EDGE_01)
            left[companion] = row
        elif present == {EDGE_23} and row["class_changed"]:
            companion = next(e for e in pair if e != EDGE_23)
            right[companion] = row

    if len(left) != 16 or len(right) != 16:
        raise AssertionError("expected 16 changed pairs for each exclusive exchanged edge")
    if set(left) != set(right):
        raise AssertionError(
            f"changed pairs do not share a common-companion bijection: "
            f"left-only={sorted(set(left)-set(right))}, "
            f"right-only={sorted(set(right)-set(left))}"
        )

    matches = []
    for companion in sorted(left):
        a, b = left[companion], right[companion]
        if a["selected_class"] != b["alternative_class"] or a["alternative_class"] != b["selected_class"]:
            raise AssertionError(f"paired transitions are not reverses for companion {companion}")
        if a["scenario_count"] != b["scenario_count"]:
            raise AssertionError(f"scenario exposure differs for companion {companion}")
        matches.append({
            "common_companion_edge": list(companion),
            "edge_01_pair": a["edges"],
            "edge_01_transition": f'{a["selected_class"]}->{a["alternative_class"]}',
            "edge_23_pair": b["edges"],
            "edge_23_transition": f'{b["selected_class"]}->{b["alternative_class"]}',
            "scenario_count_each": a["scenario_count"],
        })

    if len(unchanged_special) != 1 or unchanged_special[0]["class_changed"]:
        raise AssertionError("the unique pair containing both exchanged edges must remain unchanged")
    if len(matches) != 16 or len({tuple(x["common_companion_edge"]) for x in matches}) != 16:
        raise AssertionError("matching is not a bijection")
    return {
        "pair_count": result["pair_count"],
        "scenario_count": result["scenario_count"],
        "matched_pair_count": len(matches),
        "matched_companion_edges": [x["common_companion_edge"] for x in matches],
        "reciprocal_transition_pairing": matches,
        "both_exchange_edges_pair_preserved": unchanged_special[0]["edges"],
        "scope": "Exact pairing by common companion edge for the fixed AH.429 census and the two examined primary MSTs; not a universal theorem."
    }

if __name__ == "__main__":
    print(verify())
