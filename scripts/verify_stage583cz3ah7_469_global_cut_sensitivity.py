#!/usr/bin/env python3
"""AH.7.469: exhaustive audit of the cut formula for secondary sensitivity."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7466", HERE / "verify_stage583cz3ah7_466_secondary_lower_envelopes.py"
)
AH466 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH466)
AH456 = AH466.AH456


def _components(vertices, tree, removed):
    adjacency = {v: [] for v in vertices}
    for a, b in tree:
        if (a, b) == removed:
            continue
        adjacency[a].append(b)
        adjacency[b].append(a)
    seen, parts = set(), []
    for start in vertices:
        if start in seen:
            continue
        stack, part = [start], set()
        seen.add(start)
        while stack:
            v = stack.pop()
            part.add(v)
            for u in adjacency[v]:
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        parts.append(part)
    if len(parts) != 2:
        raise AssertionError("A tree edge must induce exactly two components")
    return parts


def _cut_boundary_count(vertices, weights, tree, edge):
    tree_set = set(tree)
    parts = _components(vertices, tree, edge)
    side = parts[0]
    if edge[0] not in side:
        side = parts[1]
    return sum(
        1 for chord in weights
        if chord not in tree_set and ((chord[0] in side) != (chord[1] in side))
    )


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    checked = 0
    tree_edge_cases = 0
    chord_cases = 0
    maximum_coefficient = 0
    coefficient_histogram = {}
    for record in records:
        tree = set(record["tree"])
        for edge in sorted(weights):
            observed = int(record["coefficients"][edge])
            if edge in tree:
                expected = _cut_boundary_count(vertices, weights, tree, edge)
                tree_edge_cases += 1
            else:
                expected = 1
                chord_cases += 1
            if observed != expected:
                raise AssertionError(
                    f"coefficient mismatch: tree={sorted(tree)}, edge={edge}, "
                    f"observed={observed}, expected={expected}"
                )
            checked += 1
            maximum_coefficient = max(maximum_coefficient, observed)
            coefficient_histogram[str(observed)] = coefficient_histogram.get(str(observed), 0) + 1
    return {
        "vertices": len(vertices),
        "edges": len(weights),
        "spanning_tree_count": len(records),
        "tree_edge_cases": tree_edge_cases,
        "chord_cases": chord_cases,
        "coefficient_checks": checked,
        "maximum_coefficient": maximum_coefficient,
        "coefficient_histogram": coefficient_histogram,
        "all_coefficients_match_cut_formula": True,
        "baseline_mst_cost": baseline["mst_cost"],
        "baseline_mst_count": baseline["mst_count"],
        "interpretation_limit": "The identity concerns the secondary functional on spanning trees of the auxiliary weighted graph; it is not a knot or link invariant.",
    }


if __name__ == "__main__":
    result = verify()
    print(json.dumps(result, sort_keys=True))
