#!/usr/bin/env python3
"""AH.7.446: pair-level class transition under the two certified primary MSTs."""
import importlib.util
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent

def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

AH445 = _load("ah7446_445", "verify_stage583cz3ah7_445_alternative_mst_geometry.py")
AH420 = AH445.AH420
AH421 = AH445.AH421
AH429 = AH445.AH429

def verify():
    selected = {AH445.normalize_edge(e) for e in AH421.verify()["selected_tree_edges"]}
    alternative = AH445.alternative_primary_tree()
    records = AH429.verify()["records"]
    by_pair = defaultdict(lambda: {
        "scenario_count": 0,
        "states": Counter(),
        "primary_nonzero": 0,
        "secondary_nonzero": 0,
        "union_nonzero": 0,
    })
    transitions = Counter()
    changed_pairs = []
    for row in records:
        pair = AH445.normalize_pair(row["edges"])
        selected_class = AH445.pair_geometry(pair, selected)["type"]
        alternative_class = AH445.pair_geometry(pair, alternative)["type"]
        transitions[(selected_class, alternative_class)] += 1
        item = by_pair[pair]
        item["scenario_count"] += 1
        p = row["mst_cost_interaction"] != 0
        s = row["secondary_interaction"] != 0
        state = "both" if p and s else "primary_only" if p else "secondary_only" if s else "none"
        item["states"][state] += 1
        item["primary_nonzero"] += int(p)
        item["secondary_nonzero"] += int(s)
        item["union_nonzero"] += int(p or s)

    pair_rows = []
    for pair in sorted(by_pair):
        a = AH445.pair_geometry(pair, selected)
        b = AH445.pair_geometry(pair, alternative)
        item = by_pair[pair]
        row = {
            "edges": [list(e) for e in pair],
            "selected_class": a["type"],
            "alternative_class": b["type"],
            "class_changed": a["type"] != b["type"],
            "scenario_count": item["scenario_count"],
            "state_counts": {k: item["states"][k] for k in ("none","primary_only","secondary_only","both")},
            "primary_nonzero_scenarios": item["primary_nonzero"],
            "secondary_nonzero_scenarios": item["secondary_nonzero"],
            "union_nonzero_scenarios": item["union_nonzero"],
        }
        pair_rows.append(row)
        if row["class_changed"]:
            changed_pairs.append(row)

    expected_pairs = 153
    if len(pair_rows) != expected_pairs or sum(x["scenario_count"] for x in pair_rows) != 578:
        raise AssertionError("pair/scenario conservation failed")
    if sum(transitions.values()) != 153:
        raise AssertionError("transition matrix must count each pair exactly once")
    if sum(x["union_nonzero_scenarios"] for x in pair_rows) != 15:
        raise AssertionError("fixed residual records changed unexpectedly")
    return {
        "selected_tree": [list(e) for e in sorted(selected)],
        "alternative_tree": [list(e) for e in sorted(alternative)],
        "pair_count": len(pair_rows),
        "scenario_count": sum(x["scenario_count"] for x in pair_rows),
        "transition_matrix_pair_counts": {
            f"{a}->{b}": transitions[(a,b)]
            for a in ("tree_tree","chord_tree","chord_chord")
            for b in ("tree_tree","chord_tree","chord_chord")
            if transitions[(a,b)]
        },
        "class_changed_pair_count": len(changed_pairs),
        "class_preserved_pair_count": len(pair_rows)-len(changed_pairs),
        "changed_pairs": changed_pairs,
        "pair_records": pair_rows,
        "residual_scenario_count": 15,
        "scope": "Pair-level deterministic comparison of geometric labels under two certified primary MSTs. Residual values are the fixed AH.429 records; no probability, causality, topological invariance, or universality is inferred."
    }

if __name__ == "__main__":
    print(verify())
