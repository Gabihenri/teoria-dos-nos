#!/usr/bin/env python3
"""AH.7.426: one-edge +/-2 sensitivity of the finite weighted MST hierarchy."""
import importlib.util
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7420", HERE / "verify_stage583cz3ah7_420_mst_cycle_profiles.py"
)
AH420 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH420)
SPEC421 = importlib.util.spec_from_file_location(
    "ah7421", HERE / "verify_stage583cz3ah7_421_lexicographic_mst_selection.py"
)
AH421 = importlib.util.module_from_spec(SPEC421)
SPEC421.loader.exec_module(AH421)


def _is_tree(vertices, chosen):
    parent = {v: v for v in vertices}

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for a, b, _ in chosen:
        ra, rb = find(a), find(b)
        if ra == rb:
            return False
        parent[ra] = rb
    return len({find(v) for v in vertices}) == 1


def _cycle_score(vertices, weights, tree):
    tree_set = set(tree)
    adjacency = {v: [] for v in vertices}
    for a, b in tree:
        w = weights[(a, b)]
        adjacency[a].append((b, w))
        adjacency[b].append((a, w))
    total = 0
    for pair, chord_weight in weights.items():
        if pair in tree_set:
            continue
        _, route_cost = AH420._tree_path(adjacency, pair[0], pair[1])
        total += route_cost + chord_weight
    return total


def _enumerate(vertices, weights):
    edges = [(a, b, w) for (a, b), w in sorted(weights.items())]
    candidates = []
    for chosen in combinations(edges, len(vertices) - 1):
        if _is_tree(vertices, chosen):
            tree = tuple(sorted((a, b) for a, b, _ in chosen))
            candidates.append((sum(w for _, _, w in chosen), tree))
    if not candidates:
        raise AssertionError("no spanning tree found")
    minimum = min(cost for cost, _ in candidates)
    mst_trees = [tree for cost, tree in candidates if cost == minimum]
    scored = [( _cycle_score(vertices, weights, tree), tree) for tree in mst_trees]
    secondary = min(score for score, _ in scored)
    winners = [tree for score, tree in scored if score == secondary]
    return {
        "mst_cost": minimum,
        "mst_count": len(mst_trees),
        "secondary_minimum": secondary,
        "secondary_minimizer_count": len(winners),
        "selected_trees": [[list(edge) for edge in tree] for tree in winners],
        "all_secondary_scores": sorted(score for score, _ in scored),
    }


def verify():
    coherence = AH420.AH411.verify()
    atlas = AH420.AH414.verify()
    vertices = sorted(item["tree_index"] for item in atlas["rooted_paths"])
    weights = {}
    for item in coherence["edge_maps"]:
        a, b = item["source_tree_index"], item["target_tree_index"]
        pair = tuple(sorted((a, b)))
        weights[pair] = len(AH420.AH414._oriented_path(item, a, b))

    baseline = _enumerate(vertices, weights)
    selected_base = {
        tuple(edge) for edge in AH421.verify()["selected_tree_edges"]
    }
    if baseline["mst_cost"] != 15 or baseline["mst_count"] != 2:
        raise AssertionError("baseline disagrees with AH.419")
    if baseline["secondary_minimum"] != 124 or baseline["secondary_minimizer_count"] != 1:
        raise AssertionError("baseline disagrees with AH.421")

    scenarios = []
    excluded_nonpositive = []
    for pair in sorted(weights):
        for delta in (-2, 2):
            changed = dict(weights)
            changed[pair] += delta
            if changed[pair] <= 0:
                excluded_nonpositive.append({
                    "perturbed_edge": list(pair),
                    "delta": delta,
                    "baseline_weight": weights[pair],
                    "reason": "weight must remain strictly positive",
                })
                continue
            result = _enumerate(vertices, changed)
            winners = [tuple(tuple(edge) for edge in tree) for tree in result["selected_trees"]]
            selected_unchanged = len(winners) == 1 and set(winners[0]) == selected_base
            scenarios.append({
                "perturbed_edge": list(pair),
                "delta": delta,
                "new_weight": changed[pair],
                **result,
                "selected_baseline_tree_unchanged": selected_unchanged,
            })

    return {
        "vertices": len(vertices),
        "edges": len(weights),
        "perturbation_scenarios": len(scenarios),
        "excluded_nonpositive_scenarios": excluded_nonpositive,
        "excluded_scenario_count": len(excluded_nonpositive),
        "baseline": baseline,
        "scenarios": scenarios,
        "primary_cost_values": sorted({row["mst_cost"] for row in scenarios}),
        "primary_mst_count_values": sorted({row["mst_count"] for row in scenarios}),
        "secondary_score_values": sorted({row["secondary_minimum"] for row in scenarios}),
        "secondary_tie_scenarios": sum(row["secondary_minimizer_count"] > 1 for row in scenarios),
        "baseline_selected_tree_preserved_scenarios": sum(
            row["selected_baseline_tree_unchanged"] for row in scenarios
        ),
        "scope": (
            "Exhaustive enumeration of all spanning trees after each of 36 "
            "single-edge integer perturbations (+/-2) of this finite 8-vertex, "
            "18-edge weighted graph. This is local discrete sensitivity, not "
            "a continuous robustness radius or a topological invariant."
        ),
    }


if __name__ == "__main__":
    print(verify())
