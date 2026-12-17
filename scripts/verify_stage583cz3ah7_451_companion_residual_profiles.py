#!/usr/bin/env python3
"""AH.7.451: compare residual profiles across AH.450 companion-edge matches."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent

def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

AH446 = load("ah7451_ah7446", "verify_stage583cz3ah7_446_pair_class_transitions.py")
AH450 = load("ah7451_ah7450", "verify_stage583cz3ah7_450_common_companion_pairing.py")

PROFILE_FIELDS = (
    "state_counts",
    "primary_nonzero_scenarios",
    "secondary_nonzero_scenarios",
    "union_nonzero_scenarios",
)

def edge(value):
    return tuple(sorted(map(int, value)))

def verify():
    base = AH446.verify()
    pairing = AH450.verify()
    records = {
        tuple(sorted(edge(e) for e in row["edges"])): row
        for row in base["pair_records"]
    }
    comparisons = []
    equal_counts = {field: 0 for field in PROFILE_FIELDS}
    for match in pairing["reciprocal_transition_pairing"]:
        a_key = tuple(sorted(edge(e) for e in match["edge_01_pair"]))
        b_key = tuple(sorted(edge(e) for e in match["edge_23_pair"]))
        a, b = records[a_key], records[b_key]
        equal = {}
        for field in PROFILE_FIELDS:
            equal[field] = a[field] == b[field]
            equal_counts[field] += int(equal[field])
        comparisons.append({
            "common_companion_edge": match["common_companion_edge"],
            "edge_01_pair": match["edge_01_pair"],
            "edge_23_pair": match["edge_23_pair"],
            "scenario_count_each": a["scenario_count"],
            "profile_equal": equal,
            "edge_01_profile": {field: a[field] for field in PROFILE_FIELDS},
            "edge_23_profile": {field: b[field] for field in PROFILE_FIELDS},
        })
    if len(comparisons) != 16 or pairing["matched_pair_count"] != 16:
        raise AssertionError("profile comparison must cover all 16 bijective matches")
    if base["pair_count"] != 153 or base["scenario_count"] != 578:
        raise AssertionError("global pair/scenario conservation failed")
    return {
        "pair_count": base["pair_count"],
        "scenario_count": base["scenario_count"],
        "matched_pair_count": len(comparisons),
        "profile_field_equal_match_counts": equal_counts,
        "profile_comparisons": comparisons,
        "scope": "Comparison of fixed AH.429 residual profiles across the AH.450 common-companion bijection; descriptive, not causal or universal."
    }

if __name__ == "__main__":
    print(verify())
