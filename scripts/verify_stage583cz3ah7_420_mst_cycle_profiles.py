#!/usr/bin/env python3
"""AH.7.420: compare fundamental-cycle profiles of all minimum spanning trees."""
import importlib.util
from itertools import combinations
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH411 = _load("ah7411", "verify_stage583cz3ah7_411_nielsen_path_coherence.py")
AH414 = _load("ah7414", "verify_stage583cz3ah7_414_rooted_nielsen_transport_atlas.py")


def _find(parent, vertex):
    while parent[vertex] != vertex:
        parent[vertex] = parent[parent[vertex]]
        vertex = parent[vertex]
    return vertex


def _tree_cost(vertices, edges):
    parent = {v: v for v in vertices}
    total = 0
    for edge in edges:
        a, b = edge["pair"]
        ra, rb = _find(parent, a), _find(parent, b)
        if ra == rb:
            return None
        parent[ra] = rb
        total += edge["weight"]
    if len({_find(parent, v) for v in vertices}) != 1:
        return None
    return total


def _tree_path(adjacency, source, target):
    previous = {source: None}
    queue = deque([source])
    while queue:
        vertex = queue.popleft()
        if vertex == target:
            break
        for neighbor, weight in adjacency[vertex]:
            if neighbor not in previous:
                previous[neighbor] = (vertex, weight)
                queue.append(neighbor)
    if target not in previous:
        raise AssertionError("tree is disconnected")
    vertices = [target]
    cost = 0
    cursor = target
    while cursor != source:
        parent, weight = previous[cursor]
        cost += weight
        cursor = parent
        vertices.append(cursor)
    return list(reversed(vertices)), cost


def verify():
    coherence = AH411.verify()
    atlas = AH414.verify()
    vertices = sorted(item["tree_index"] for item in atlas["rooted_paths"])
    edge_by_pair = {}
    edges = []
    for item in coherence["edge_maps"]:
        a, b = item["source_tree_index"], item["target_tree_index"]
        pair = tuple(sorted((a, b)))
        path = AH414._oriented_path(item, a, b)
        edge = {"pair": pair, "weight": len(path)}
        edge_by_pair[pair] = edge
        edges.append(edge)

    valid = []
    for chosen in combinations(edges, len(vertices) - 1):
        cost = _tree_cost(vertices, chosen)
        if cost is not None:
            valid.append((cost, tuple(sorted(edge["pair"] for edge in chosen))))
    minimum = min(cost for cost, _ in valid)
    trees = sorted(tree for cost, tree in valid if cost == minimum)
    if len(trees) != 2:
        raise AssertionError(f"expected the two AH.419 MSTs, found {len(trees)}")

    profiles = []
    for index, tree in enumerate(trees, start=1):
        tree_set = set(tree)
        adjacency = {v: [] for v in vertices}
        for pair in tree:
            a, b = pair
            weight = edge_by_pair[pair]["weight"]
            adjacency[a].append((b, weight))
            adjacency[b].append((a, weight))
        cycle_rows = []
        for pair, edge in sorted(edge_by_pair.items()):
            if pair in tree_set:
                continue
            route, route_cost = _tree_path(adjacency, pair[0], pair[1])
            cycle_rows.append({
                "chord": list(pair),
                "tree_route_vertices": route,
                "tree_route_moves": route_cost,
                "chord_moves": edge["weight"],
                "cycle_total_moves": route_cost + edge["weight"],
                "chord_saves_moves": route_cost - edge["weight"],
                "cycle_edges": len(route),
            })
        profiles.append({
            "tree_id": index,
            "tree_edges": [list(pair) for pair in tree],
            "tree_cost": minimum,
            "chord_count": len(cycle_rows),
            "fundamental_cycles": cycle_rows,
            "sum_tree_routes_moves": sum(row["tree_route_moves"] for row in cycle_rows),
            "sum_chords_moves": sum(row["chord_moves"] for row in cycle_rows),
            "sum_fundamental_cycle_total_moves": sum(row["cycle_total_moves"] for row in cycle_rows),
            "max_fundamental_cycle_total_moves": max(row["cycle_total_moves"] for row in cycle_rows),
            "chords_cheaper_count": sum(row["chord_saves_moves"] > 0 for row in cycle_rows),
            "chords_equal_count": sum(row["chord_saves_moves"] == 0 for row in cycle_rows),
            "chords_costlier_count": sum(row["chord_saves_moves"] < 0 for row in cycle_rows),
        })

    return {
        "vertices": len(vertices),
        "edges": len(edges),
        "minimum_tree_cost": minimum,
        "minimum_tree_count": len(trees),
        "profiles": profiles,
        "tree_edge_symmetric_difference": [
            list(pair) for pair in sorted(set(trees[0]) ^ set(trees[1]))
        ],
        "same_mandatory_six_edges": len(set(trees[0]) & set(trees[1])) == 6,
        "all_profiles_have_11_fundamental_cycles": all(p["chord_count"] == 11 for p in profiles),
        "scope": (
            "Compares fundamental-cycle cost profiles for both minimum spanning "
            "trees of the finite weighted exchange graph. Weights are lengths of "
            "existing certified Nielsen edge paths; this does not establish "
            "globally shortest Nielsen representatives outside the graph."
        ),
    }


if __name__ == "__main__":
    print(verify())
