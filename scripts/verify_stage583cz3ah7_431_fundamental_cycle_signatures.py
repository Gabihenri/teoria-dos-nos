#!/usr/bin/env python3
"""AH.7.431: fundamental-cycle signatures of nonzero-residual edge pairs."""
import importlib.util
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7429", HERE / "verify_stage583cz3ah7_429_interaction_residuals.py"
)
AH429 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH429)

BASE_TREE = {
    (0, 2), (1, 3), (2, 3), (2, 4), (2, 7), (4, 5), (6, 7)
}


def tree_path(adjacency, start, goal):
    stack = [(start, [start])]
    seen = set()
    while stack:
        node, path = stack.pop()
        if node == goal:
            return path
        if node in seen:
            continue
        seen.add(node)
        for nxt in adjacency[node]:
            if nxt not in seen:
                stack.append((nxt, path + [nxt]))
    raise ValueError("baseline tree is disconnected")


def fundamental_cycle_signature(edge, tree_edges=BASE_TREE):
    """Return the chord plus its unique tree path; tree edges have no chord cycle."""
    edge = tuple(sorted(edge))
    if edge in tree_edges:
        return None
    adjacency = {}
    for a, b in tree_edges:
        adjacency.setdefault(a, []).append(b)
        adjacency.setdefault(b, []).append(a)
    path = tree_path(adjacency, edge[0], edge[1])
    path_edges = {
        tuple(sorted((a, b))) for a, b in zip(path, path[1:])
    }
    return path_edges | {edge}


def verify():
    result = AH429.verify()
    all_edges = {
        tuple(sorted(edge))
        for row in result["records"]
        for edge in row["edges"]
    }
    signatures = {
        edge: fundamental_cycle_signature(edge)
        for edge in sorted(all_edges)
    }

    grouped = {}
    for row in result["records"]:
        if row["mst_cost_interaction"] or row["secondary_interaction"]:
            pair = tuple(tuple(sorted(edge)) for edge in row["edges"])
            grouped.setdefault(pair, []).append(row)

    pair_rows = []
    for pair, rows in sorted(grouped.items()):
        a, b = pair
        ca, cb = signatures[a], signatures[b]
        if ca is not None and cb is not None:
            overlap = sorted(ca & cb)
            relation = "both_chords"
        elif ca is not None or cb is not None:
            chord_cycle = ca if ca is not None else cb
            tree_edge = b if ca is not None else a
            overlap = [tree_edge] if tree_edge in chord_cycle else []
            relation = "chord_and_tree_edge"
        else:
            overlap = []
            relation = "both_tree_edges"
        pair_rows.append({
            "edges": [list(a), list(b)],
            "relation": relation,
            "fundamental_cycle_overlap_edges": [list(e) for e in overlap],
            "overlap_size": len(overlap),
            "nonzero_scenarios": len(rows),
            "residual_pairs": sorted({
                (r["mst_cost_interaction"], r["secondary_interaction"])
                for r in rows
            }),
        })

    relation_counts = Counter(row["relation"] for row in pair_rows)
    overlap_counts = Counter(row["overlap_size"] for row in pair_rows)
    return {
        "valid_scenarios": result["valid_scenarios"],
        "nonzero_scenarios": sum(len(v) for v in grouped.values()),
        "distinct_nonzero_pairs": len(pair_rows),
        "relation_counts": dict(sorted(relation_counts.items())),
        "cycle_overlap_size_counts": dict(sorted(overlap_counts.items())),
        "pairs": pair_rows,
        "scope": (
            "Fundamental-cycle support relative to the fixed AH.421 spanning tree. "
            "For a chord, its fundamental cycle is the chord plus the unique tree path. "
            "For a tree edge, the comparison tests whether it lies on the chord's "
            "fundamental cycle. This is a finite-graph structural diagnostic."
        ),
    }


if __name__ == "__main__":
    print(verify())
