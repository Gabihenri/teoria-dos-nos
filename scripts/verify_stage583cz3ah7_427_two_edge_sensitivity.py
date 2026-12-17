#!/usr/bin/env python3
"""AH.7.427: exhaustive pairwise simultaneous +/-1 edge perturbations."""
import importlib.util
from itertools import combinations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent

def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

AH425 = _load("ah7425", "verify_stage583cz3ah7_425_single_edge_sensitivity.py")
AH420 = _load("ah7420", "verify_stage583cz3ah7_420_mst_cycle_profiles.py")
AH421 = _load("ah7421", "verify_stage583cz3ah7_421_lexicographic_mst_selection.py")


def verify():
    coherence = AH420.AH411.verify()
    atlas = AH420.AH414.verify()
    vertices = sorted(item["tree_index"] for item in atlas["rooted_paths"])
    weights = {}
    for item in coherence["edge_maps"]:
        a, b = item["source_tree_index"], item["target_tree_index"]
        pair = tuple(sorted((a, b)))
        weights[pair] = len(AH420.AH414._oriented_path(item, a, b))

    baseline = AH425._enumerate(vertices, weights)
    selected_base = {tuple(edge) for edge in AH421.verify()["selected_tree_edges"]}
    if (baseline["mst_cost"], baseline["mst_count"], baseline["secondary_minimum"]) != (15, 2, 124):
        raise AssertionError("baseline disagrees with AH.419/AH.421")

    scenarios, excluded = [], []
    for edge_a, edge_b in combinations(sorted(weights), 2):
        for delta_a, delta_b in product((-1, 1), repeat=2):
            changed = dict(weights)
            changed[edge_a] += delta_a
            changed[edge_b] += delta_b
            record = {
                "perturbed_edges": [list(edge_a), list(edge_b)],
                "deltas": [delta_a, delta_b],
                "baseline_weights": [weights[edge_a], weights[edge_b]],
            }
            invalid = [list(edge) for edge in (edge_a, edge_b) if changed[edge] <= 0]
            if invalid:
                excluded.append({**record, "excluded_edges": invalid,
                                 "reason": "weight must remain strictly positive"})
                continue
            result = AH425._enumerate(vertices, changed)
            winners = [tuple(tuple(edge) for edge in tree) for tree in result["selected_trees"]]
            preserved = len(winners) == 1 and set(winners[0]) == selected_base
            scenarios.append({**record, **result,
                              "selected_baseline_tree_unchanged": preserved})

    return {
        "vertices": len(vertices),
        "edges": len(weights),
        "candidate_scenarios": 4 * len(list(combinations(weights, 2))),
        "valid_scenarios": len(scenarios),
        "excluded_scenarios": len(excluded),
        "excluded_details": excluded,
        "baseline": baseline,
        "primary_cost_values": sorted({r["mst_cost"] for r in scenarios}),
        "primary_mst_count_values": sorted({r["mst_count"] for r in scenarios}),
        "secondary_score_values": sorted({r["secondary_minimum"] for r in scenarios}),
        "secondary_tie_scenarios": sum(r["secondary_minimizer_count"] > 1 for r in scenarios),
        "selected_baseline_tree_preserved": sum(r["selected_baseline_tree_unchanged"] for r in scenarios),
        "scenario_outcomes": [
            {
                "edges": r["perturbed_edges"],
                "deltas": r["deltas"],
                "mst_cost": r["mst_cost"],
                "mst_count": r["mst_count"],
                "secondary_minimum": r["secondary_minimum"],
                "secondary_minimizer_count": r["secondary_minimizer_count"],
                "selected_trees": r["selected_trees"],
            }
            for r in scenarios
        ],
        "changed_winner_scenarios": [
            {"edges": r["perturbed_edges"], "deltas": r["deltas"],
             "mst_cost": r["mst_cost"], "mst_count": r["mst_count"],
             "secondary_minimum": r["secondary_minimum"]}
            for r in scenarios if not r["selected_baseline_tree_unchanged"]
        ],
        "scope": "Exhaustive spanning-tree enumeration for simultaneous +/-1 perturbations of each pair of distinct edges in this finite weighted graph; not continuous robustness or a topological invariant.",
    }


if __name__ == "__main__":
    print(verify())
