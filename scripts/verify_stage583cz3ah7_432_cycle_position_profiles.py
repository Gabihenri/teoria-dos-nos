#!/usr/bin/env python3
"""AH.7.432: cycle-length and edge-position profiles of interaction pairs."""
import importlib.util
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7431", HERE / "verify_stage583cz3ah7_431_fundamental_cycle_signatures.py"
)
AH431 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH431)

TREE = AH431.BASE_TREE


def tree_adjacency(tree_edges=TREE):
    adjacency = {}
    for a, b in tree_edges:
        adjacency.setdefault(a, []).append(b)
        adjacency.setdefault(b, []).append(a)
    return adjacency


def path_edges(path):
    return [tuple(sorted(pair)) for pair in zip(path, path[1:])]


def tree_distance(adjacency, start, goal):
    path = AH431.tree_path(adjacency, start, goal)
    return len(path) - 1


def pair_geometry(pair, tree_edges=TREE):
    a, b = (tuple(sorted(edge)) for edge in pair)
    adjacency = tree_adjacency(tree_edges)
    a_tree, b_tree = a in tree_edges, b in tree_edges
    if a_tree != b_tree:
        chord, tree_edge = (b, a) if a_tree else (a, b)
        path = AH431.tree_path(adjacency, chord[0], chord[1])
        cycle_path = path_edges(path)
        index = cycle_path.index(tree_edge)
        return {
            "type": "chord_tree",
            "chord": list(chord),
            "tree_edge": list(tree_edge),
            "fundamental_cycle_length": len(cycle_path) + 1,
            "tree_path_length": len(cycle_path),
            "tree_edge_position_from_chord_endpoint": index,
            "distance_to_nearest_chord_endpoint": min(index, len(cycle_path) - 1 - index),
        }
    if a_tree and b_tree:
        distances = [
            tree_distance(adjacency, u, v)
            for u in a for v in b
        ]
        return {
            "type": "tree_tree",
            "shared_endpoints": sorted(set(a) & set(b)),
            "minimum_endpoint_tree_distance": min(distances),
        }
    raise ValueError("Expected each pair to contain at least one baseline-tree edge")


def verify():
    base = AH431.verify()
    rows = []
    for item in base["pairs"]:
        geometry = pair_geometry(item["edges"])
        rows.append({
            "edges": item["edges"],
            **geometry,
            "nonzero_scenarios": item["nonzero_scenarios"],
            "residual_pairs": item["residual_pairs"],
        })
    return {
        "valid_scenarios": base["valid_scenarios"],
        "nonzero_scenarios": base["nonzero_scenarios"],
        "distinct_nonzero_pairs": len(rows),
        "pair_type_counts": dict(sorted(Counter(r["type"] for r in rows).items())),
        "cycle_length_counts": dict(sorted(Counter(
            r["fundamental_cycle_length"] for r in rows if r["type"] == "chord_tree"
        ).items())),
        "tree_pair_distance_counts": dict(sorted(Counter(
            r["minimum_endpoint_tree_distance"] for r in rows if r["type"] == "tree_tree"
        ).items())),
        "pairs": rows,
        "scope": (
            "Finite descriptive geometry relative to the fixed AH.421 tree. "
            "Cycle length and endpoint distance are not topological invariants "
            "of knots or links and do not establish causality."
        ),
    }


if __name__ == "__main__":
    print(verify())
