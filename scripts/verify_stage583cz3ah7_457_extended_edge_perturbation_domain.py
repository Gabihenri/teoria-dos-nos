#!/usr/bin/env python3
"""AH.7.457: extend the all-edge discrete perturbation census to |delta| <= 3."""
import json
from collections import defaultdict
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7456", HERE / "verify_stage583cz3ah7_456_all_edge_response_classes.py"
)
AH456 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH456)
AH425 = AH456.AH425
DELTAS = (-3, -2, -1, 1, 2, 3)


def _tree_signature(row):
    return tuple(sorted(
        tuple(sorted(tuple(map(int, edge)) for edge in tree))
        for tree in row["selected_trees"]
    ))


def _numeric_signature(rows):
    return tuple(
        (row["delta"], row["mst_cost"], row["mst_count"],
         row["secondary_minimum"], row["secondary_minimizer_count"])
        for row in rows
    )


def _complete_signature(rows):
    return tuple(
        (row["delta"], row["mst_cost"], row["mst_count"],
         row["secondary_minimum"], row["secondary_minimizer_count"],
         _tree_signature(row))
        for row in rows
    )


def verify():
    vertices, weights, baseline, selected_base = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    by_edge = {}
    excluded = []
    scenario_count = 0

    for edge in sorted(weights):
        rows = []
        for delta in DELTAS:
            new_weight = weights[edge] + delta
            if new_weight <= 0:
                excluded.append({
                    "edge": list(edge), "delta": delta,
                    "baseline_weight": weights[edge],
                    "reason": "perturbed weight must remain strictly positive",
                })
                continue
            result = AH456._enumerate_perturbation(
                vertices, weights, records, edge, delta
            )
            winners = [tuple(tuple(pair) for pair in tree)
                       for tree in result["selected_trees"]]
            rows.append({
                "delta": delta,
                "new_weight": new_weight,
                **result,
                "baseline_selected_tree_is_unique_winner": (
                    len(winners) == 1 and set(winners[0]) == selected_base
                ),
            })
            scenario_count += 1
        by_edge[edge] = rows

    numeric_groups = defaultdict(list)
    complete_groups = defaultdict(list)
    edge_profiles = []
    for edge, rows in sorted(by_edge.items()):
        numeric_groups[_numeric_signature(rows)].append(edge)
        complete_groups[_complete_signature(rows)].append(edge)
        edge_profiles.append({
            "edge": list(edge),
            "baseline_weight": weights[edge],
            "admissible_deltas": [row["delta"] for row in rows],
            "profiles": rows,
            "baseline_tree_preserved_count": sum(
                row["baseline_selected_tree_is_unique_winner"] for row in rows
            ),
        })

    def serialize(groups):
        return [
            {"edges": [list(edge) for edge in members],
             "class_size": len(members)}
            for members in sorted(groups.values(),
                                  key=lambda group: (group[0], len(group)))
        ]

    return {
        "vertices": len(vertices),
        "edges": len(weights),
        "baseline": baseline,
        "deltas_requested": list(DELTAS),
        "candidate_scenarios": len(weights) * len(DELTAS),
        "scenario_count": scenario_count,
        "excluded_scenarios": excluded,
        "excluded_count": len(excluded),
        "edge_profiles": edge_profiles,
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
            item["baseline_tree_preserved_count"] for item in edge_profiles
        ),
        "scope": (
            "Exact exhaustive spanning-tree enumeration for every admissible "
            "isolated integer perturbation delta in {-3,-2,-1,+1,+2,+3} on each "
            "edge of this finite weighted graph. Numeric response classes compare "
            "MST cost, MST multiplicity, secondary minimum and its multiplicity; "
            "complete classes additionally require identical selected edge sets. "
            "The admissible delta domain is included in each signature. This is a "
            "finite discrete census, not continuous robustness or a topological invariant."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
