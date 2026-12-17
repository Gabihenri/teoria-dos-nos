#!/usr/bin/env python3
"""AH.7.423: root sensitivity of weighted shortest-path spanning trees."""
import importlib.util
import heapq
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7420", HERE / "verify_stage583cz3ah7_420_mst_cycle_profiles.py"
)
AH420 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH420)


def _dijkstra_tree(vertices, edge_by_pair, root):
    adjacency = {v: [] for v in vertices}
    for (a, b), item in edge_by_pair.items():
        w = item["weight"]
        adjacency[a].append((b, w))
        adjacency[b].append((a, w))
    for v in vertices:
        adjacency[v].sort()

    best = {root: (0, (root,))}
    parent = {root: None}
    heap = [(0, (root,), root)]
    while heap:
        distance, path, vertex = heapq.heappop(heap)
        if best.get(vertex) != (distance, path):
            continue
        for neighbor, weight in adjacency[vertex]:
            candidate = (distance + weight, path + (neighbor,))
            if neighbor not in best or candidate < best[neighbor]:
                best[neighbor] = candidate
                parent[neighbor] = vertex
                heapq.heappush(heap, (candidate[0], candidate[1], neighbor))
    if set(best) != set(vertices):
        raise AssertionError(f"weighted shortest-path tree from {root} is disconnected")
    tree = tuple(sorted(tuple(sorted((v, p))) for v, p in parent.items() if p is not None))
    return tree, parent, {str(v): best[v][0] for v in vertices}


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
    vertices = sorted({v for pair in edge_by_pair for v in pair})
    rows = []
    for root in vertices:
        tree, parent, distances = _dijkstra_tree(vertices, edge_by_pair, root)
        rows.append({
            "root": root,
            "parent_map": {str(k): parent[k] for k in vertices},
            "root_distances": distances,
            **_profile(vertices, edge_by_pair, tree),
        })
    distinct_trees = {
        tuple(tuple(edge) for edge in row["tree_edges"]) for row in rows
    }
    return {
        "vertices": len(vertices),
        "edges": len(edge_by_pair),
        "roots_examined": len(rows),
        "distinct_shortest_path_trees": len(distinct_trees),
        "tree_costs": sorted({row["tree_cost"] for row in rows}),
        "cycle_scores": sorted({row["cycle_score"] for row in rows}),
        "minimum_tree_cost_among_rooted_shortest_path_trees": min(
            row["tree_cost"] for row in rows
        ),
        "minimum_cycle_score_among_rooted_shortest_path_trees": min(
            row["cycle_score"] for row in rows
        ),
        "root_profiles": rows,
        "all_roots_span": all(row["chord_count"] == 11 for row in rows),
        "scope": (
            "Deterministic Dijkstra shortest-path trees from each root, with "
            "lexicographic vertex-path tie-breaking. Tree edge weights are the "
            "lengths of the finite certified Nielsen edge paths. This does not "
            "enumerate all spanning trees or establish global shortest Nielsen "
            "representatives in Aut(F5)."
        ),
    }


if __name__ == "__main__":
    print(verify())
