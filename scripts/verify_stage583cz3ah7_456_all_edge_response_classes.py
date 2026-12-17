#!/usr/bin/env python3
"""AH.7.456: exact discrete response census for every edge in the finite graph.\n\nThe admissible perturbation domain is recorded per edge and included in class keys.\n"""
import importlib.util
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7456_ah7425", HERE / "verify_stage583cz3ah7_425_single_edge_sensitivity.py"
)
AH425 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH425)
AH420, AH421 = AH425.AH420, AH425.AH421
DELTAS = (-2, -1, 1, 2)


def _baseline():
    coherence = AH420.AH411.verify()
    atlas = AH420.AH414.verify()
    vertices = sorted(item["tree_index"] for item in atlas["rooted_paths"])
    weights = {}
    for item in coherence["edge_maps"]:
        a, b = item["source_tree_index"], item["target_tree_index"]
        weights[tuple(sorted((a, b)))] = len(AH420.AH414._oriented_path(item, a, b))
    base = AH425._enumerate(vertices, weights)
    selected_base = {tuple(edge) for edge in AH421.verify()["selected_tree_edges"]}
    if (base["mst_cost"], base["mst_count"], base["secondary_minimum"],
            base["secondary_minimizer_count"]) != (15, 2, 124, 1):
        raise AssertionError("reconstructed baseline disagrees with AH.419/AH.421")
    return vertices, weights, base, selected_base


def _precompute_tree_response(vertices, weights):
    """Precompute exact primary and secondary scores plus edge sensitivities.

    Changing one edge weight by delta changes a tree cost by delta iff the
    edge belongs to the tree. Its fundamental-cycle aggregate changes by
    delta times the number of fundamental cycles containing that edge.
    """
    edge_pairs = tuple(sorted(weights))
    trees = AH425._spanning_tree_edge_sets(tuple(vertices), edge_pairs)
    records = []
    for tree in trees:
        tree_set = set(tree)
        adjacency = {vertex: [] for vertex in vertices}
        for a, b in tree:
            weight = weights[(a, b)]
            adjacency[a].append((b, weight))
            adjacency[b].append((a, weight))
        secondary = 0
        coefficients = {edge: 0 for edge in edge_pairs}
        for chord, chord_weight in weights.items():
            if chord in tree_set:
                continue
            path, route_cost = AH420._tree_path(adjacency, chord[0], chord[1])
            secondary += route_cost + chord_weight
            coefficients[chord] += 1
            for a, b in zip(path, path[1:]):
                coefficients[tuple(sorted((a, b)))] += 1
        records.append({
            "tree": tree,
            "primary": sum(weights[edge] for edge in tree),
            "secondary": secondary,
            "coefficients": coefficients,
        })
    return records


def _enumerate_perturbation(vertices, weights, records, edge, delta):
    changed_weight = weights[edge] + delta
    candidates = [
        (record["primary"] + (delta if edge in record["tree"] else 0), record)
        for record in records
    ]
    minimum = min(cost for cost, _ in candidates)
    mst_records = [record for cost, record in candidates if cost == minimum]
    scored = [
        (record["secondary"] + delta * record["coefficients"][edge], record)
        for record in mst_records
    ]
    secondary = min(score for score, _ in scored)
    winners = [record["tree"] for score, record in scored if score == secondary]

    # Independent direct recomputation guards the sensitivity identity.
    changed = dict(weights)
    changed[edge] = changed_weight
    for score, record in scored:
        direct = AH425._cycle_score(vertices, changed, record["tree"])
        if score != direct:
            raise AssertionError(
                f"secondary sensitivity mismatch for edge {edge}, delta {delta}"
            )
    return {
        "mst_cost": minimum,
        "mst_count": len(mst_records),
        "secondary_minimum": secondary,
        "secondary_minimizer_count": len(winners),
        "selected_trees": [[list(pair) for pair in tree] for tree in winners],
        "all_secondary_scores": sorted(score for score, _ in scored),
    }


def _tree_signature(row):
    return tuple(sorted(
        tuple(sorted(tuple(map(int, edge)) for edge in tree))
        for tree in row["selected_trees"]
    ))


def _numeric_signature(rows):
    return tuple((row["delta"], row["mst_cost"], row["mst_count"],
                  row["secondary_minimum"], row["secondary_minimizer_count"])
                 for row in rows)


def _complete_signature(rows):
    return tuple((row["delta"], row["mst_cost"], row["mst_count"],
                  row["secondary_minimum"], row["secondary_minimizer_count"],
                  _tree_signature(row)) for row in rows)


def verify():
    vertices, weights, baseline, selected_base = _baseline()
    by_edge = {}
    excluded = []
    scenario_count = 0
    for edge in sorted(weights):
        rows = []
        for delta in DELTAS:
            new_weight = weights[edge] + delta
            if new_weight <= 0:
                excluded.append({"edge": list(edge), "delta": delta,
                                 "baseline_weight": weights[edge],
                                 "reason": "perturbed weight must remain strictly positive"})
                continue
            changed = dict(weights)
            changed[edge] = new_weight
            result = AH425._enumerate(vertices, changed)
            winners = [tuple(tuple(x) for x in tree) for tree in result["selected_trees"]]
            rows.append({
                "delta": delta, "new_weight": new_weight, **result,
                "baseline_selected_tree_is_unique_winner": (
                    len(winners) == 1 and set(winners[0]) == selected_base
                ),
            })
            scenario_count += 1
        by_edge[edge] = rows

    numeric_groups, complete_groups = defaultdict(list), defaultdict(list)
    edge_rows = []
    for edge, rows in sorted(by_edge.items()):
        numeric_groups[_numeric_signature(rows)].append(edge)
        complete_groups[_complete_signature(rows)].append(edge)
        edge_rows.append({
            "edge": list(edge), "baseline_weight": weights[edge],
            "admissible_deltas": [row["delta"] for row in rows],
            "profiles": rows,
            "baseline_tree_preserved_count": sum(
                row["baseline_selected_tree_is_unique_winner"] for row in rows
            ),
            "profile_signature": _numeric_signature(rows),
        })

    def serialize(groups):
        return [
            {"edges": [list(edge) for edge in members], "class_size": len(members)}
            for members in sorted(groups.values(), key=lambda group: (group[0], len(group)))
        ]

    return {
        "vertices": len(vertices), "edges": len(weights),
        "baseline": baseline, "deltas_requested": list(DELTAS),
        "scenario_count": scenario_count, "excluded_scenarios": excluded,
        "excluded_count": len(excluded),
        "edge_profiles": edge_rows,
        "numeric_response_classes": serialize(numeric_groups),
        "complete_response_classes": serialize(complete_groups),
        "numeric_class_count": len(numeric_groups),
        "complete_class_count": len(complete_groups),
        "numeric_class_size_distribution": sorted(
            (size, sum(len(group) == size for group in numeric_groups.values()))
            for size in {len(group) for group in numeric_groups.values()}
        ),
        "complete_class_size_distribution": sorted(
            (size, sum(len(group) == size for group in complete_groups.values()))
            for size in {len(group) for group in complete_groups.values()}
        ),
        "baseline_selected_tree_preserved_scenarios": sum(
            row["baseline_tree_preserved_count"] for row in edge_rows
        ),
        "scope": (
            "Exact exhaustive spanning-tree enumeration for every admissible isolated "
            "integer perturbation delta in {-2,-1,+1,+2} on each edge of this finite "
            "weighted graph. Numeric response classes compare the ordered vector of "
            "MST cost, MST multiplicity, secondary minimum and secondary multiplicity; "
            "complete classes additionally require identical selected edge sets. "
            "The admissible delta domain is part of each signature. This is a finite "
            "discrete census, not a continuous robustness result, causal explanation, "
            "or topological invariant."
        ),
    }


if __name__ == "__main__":
    print(verify())
