#!/usr/bin/env python3
"""AH.7.422: root sensitivity of deterministic BFS spanning-tree profiles."""
import importlib.util
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7420", HERE / "verify_stage583cz3ah7_420_mst_cycle_profiles.py"
)
AH420 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH420)


def _bfs_tree(vertices, edge_by_pair, root):
    adjacency = {v: [] for v in vertices}
    for a, b in edge_by_pair:
        adjacency[a].append(b)
        adjacency[b].append(a)
    for v in vertices:
        adjacency[v].sort()
    seen = {root}
    queue = deque([root])
    tree = []
    parent = {root: None}
    while queue:
        current = queue.popleft()
        for nxt in adjacency[current]:
            if nxt not in seen:
                seen.add(nxt)
                parent[nxt] = current
                tree.append(tuple(sorted((current, nxt))))
                queue.append(nxt)
    if seen != set(vertices):
        raise AssertionError(f"BFS from {root} did not span the graph")
    return tuple(sorted(tree)), parent


def _profile(vertices, edge_by_pair, tree):
    tree_set = set(tree)
    adjacency = {v: [] for v in vertices}
    tree_cost = 0
    for pair in tree:
        weight = edge_by_pair[pair]["weight"]
        a, b = pair
        adjacency[a].append((b, weight))
        adjacency[b].append((a, weight))
        tree_cost += weight

    cycles = []
    for pair, edge in sorted(edge_by_pair.items()):
        if pair in tree_set:
            continue
        route, route_cost = AH420._tree_path(adjacency, pair[0], pair[1])
        cycles.append({
            "chord": list(pair),
            "tree_route": route,
            "tree_route_moves": route_cost,
            "chord_moves": edge["weight"],
            "cycle_total_moves": route_cost + edge["weight"],
        })
    return {
        "tree_edges": [list(pair) for pair in tree],
        "tree_cost": tree_cost,
        "chord_count": len(cycles),
        "cycle_score": sum(c["cycle_total_moves"] for c in cycles),
        "max_cycle_cost": max(c["cycle_total_moves"] for c in cycles),
        "cycles": cycles,
    }


def verify():
    coherence = AH420.AH411.verify()
    edge_by_pair = {}
    for item in coherence["edge_maps"]:
        pair = tuple(sorted((item["source_tree_index"], item["target_tree_index"])))
        edge_by_pair[pair] = {"weight": len(item["path"])}
    vertices = sorted({
        v for pair in edge_by_pair for v in pair
    })
    rows = []
    for root in vertices:
        tree, parent = _bfs_tree(vertices, edge_by_pair, root)
        profile = _profile(vertices, edge_by_pair, tree)
        rows.append({
            "root": root,
            "parent_map": {str(k): parent[k] for k in vertices},
            **profile,
        })

    unique_trees = {tuple(tuple(edge) for edge in row["tree_edges"]) for row in rows}
    minimum_bfs_cost = min(row["tree_cost"] for row in rows)
    minimum_bfs_score = min(
        row["cycle_score"] for row in rows
        if row["tree_cost"] == minimum_bfs_cost
    )
    return {
        "vertices": len(vertices),
        "edges": len(edge_by_pair),
        "roots_examined": len(rows),
        "distinct_bfs_trees": len(unique_trees),
        "bfs_tree_costs": sorted({row["tree_cost"] for row in rows}),
        "bfs_cycle_scores": sorted({row["cycle_score"] for row in rows}),
        "minimum_bfs_tree_cost": minimum_bfs_cost,
        "minimum_cycle_score_among_minimum_cost_bfs_trees": minimum_bfs_score,
        "root_profiles": rows,
        "all_roots_span": all(row["chord_count"] == 11 for row in rows),
        "scope": (
            "Deterministic BFS trees are recomputed from every root using sorted "
            "neighbor order. Their weighted tree and fundamental-cycle scores are "
            "compared on the fixed finite exchange graph. This measures root "
            "sensitivity of this BFS construction; it does not classify all "
            "spanning trees or prove a topological invariant."
        ),
    }


if __name__ == "__main__":
    print(verify())
