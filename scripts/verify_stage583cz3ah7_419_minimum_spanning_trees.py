#!/usr/bin/env python3
"""AH.7.419: exhaustive minimum-spanning-tree analysis of the weighted exchange graph."""
import importlib.util
from itertools import combinations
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


def verify():
    coherence = AH411.verify()
    atlas = AH414.verify()
    vertices = sorted(item["tree_index"] for item in atlas["rooted_paths"])
    edge_by_pair = {}
    edges = []
    for item in coherence["edge_maps"]:
        a, b = item["source_tree_index"], item["target_tree_index"]
        pair = tuple(sorted((a, b)))
        if pair in edge_by_pair:
            raise AssertionError(f"duplicate edge {pair}")
        path = AH414._oriented_path(item, a, b)
        edge = {"pair": pair, "weight": len(path)}
        edge_by_pair[pair] = edge
        edges.append(edge)
    edges.sort(key=lambda item: (item["weight"], item["pair"]))

    rooted_tree_edges = set()
    for rooted in atlas["rooted_paths"]:
        route = rooted["vertices"]
        for a, b in zip(route, route[1:]):
            rooted_tree_edges.add(tuple(sorted((a, b))))
    if len(rooted_tree_edges) != len(vertices) - 1:
        raise AssertionError("rooted atlas does not define a spanning tree")
    rooted_tree_cost = sum(edge_by_pair[pair]["weight"] for pair in rooted_tree_edges)

    best_cost = None
    mst_count = 0
    valid_spanning_trees = 0
    edge_frequency = {edge["pair"]: 0 for edge in edges}
    for chosen in combinations(edges, len(vertices) - 1):
        cost = _tree_cost(vertices, chosen)
        if cost is None:
            continue
        valid_spanning_trees += 1
        if best_cost is None or cost < best_cost:
            best_cost = cost
            mst_count = 0
            edge_frequency = {edge["pair"]: 0 for edge in edges}
        if cost == best_cost:
            mst_count += 1
            for edge in chosen:
                edge_frequency[edge["pair"]] += 1

    if valid_spanning_trees == 0 or mst_count == 0:
        raise AssertionError("no spanning tree or minimum spanning tree found")
    mandatory_edges = sorted(pair for pair, count in edge_frequency.items() if count == mst_count)
    optional_edges = sorted(pair for pair, count in edge_frequency.items() if 0 < count < mst_count)
    excluded_edges = sorted(pair for pair, count in edge_frequency.items() if count == 0)
    return {
        "vertices": len(vertices),
        "edges": len(edges),
        "spanning_trees_exhaustively_examined": valid_spanning_trees,
        "all_7_edge_subsets_examined": len(list(combinations(edges, len(vertices) - 1))),
        "rooted_atlas_tree_cost": rooted_tree_cost,
        "minimum_spanning_tree_cost": best_cost,
        "rooted_tree_cost_excess": rooted_tree_cost - best_cost,
        "minimum_spanning_tree_count": mst_count,
        "mandatory_mst_edges": [list(pair) for pair in mandatory_edges],
        "optional_mst_edges": [
            {"edge": list(pair), "occurrences": edge_frequency[pair]}
            for pair in optional_edges
        ],
        "excluded_from_all_msts": [list(pair) for pair in excluded_edges],
        "edge_frequencies": [
            {"edge": list(pair), "occurrences": edge_frequency[pair]}
            for pair in sorted(edge_frequency)
        ],
        "exhaustive_minimum_certified": True,
        "scope": (
            "Exhaustive minimum-spanning-tree computation on the finite 8-vertex, "
            "18-edge exchange graph, with edge weights equal to lengths of the "
            "already certified Nielsen paths. This is a graph-theoretic optimum "
            "for those edge weights, not a global minimum Nielsen presentation "
            "in Aut(F5)."
        ),
    }


if __name__ == "__main__":
    print(verify())
