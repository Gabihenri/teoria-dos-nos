#!/usr/bin/env python3
"""AH.7.414: rooted global Nielsen transport atlas and edge compatibility."""
import importlib.util
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH411 = _load("ah7411", "verify_stage583cz3ah7_411_nielsen_path_coherence.py")
AH407 = AH411.AH407
AH402 = AH411.AH404.AH402


def _inverse_operation(operation):
    inverse = dict(operation)
    if operation["kind"] in ("left_multiply", "right_multiply"):
        inverse["power"] = -operation["power"]
    return inverse


def _oriented_path(edge, source, target):
    if (source, target) == (
        edge["source_tree_index"], edge["target_tree_index"]
    ):
        return edge["path"]
    if (target, source) == (
        edge["source_tree_index"], edge["target_tree_index"]
    ):
        return [
            _inverse_operation(operation)
            for operation in reversed(edge["path"])
        ]
    raise AssertionError("edge orientation does not match requested traversal")


def verify():
    coherence = AH411.verify()
    edge_by_pair = {
        (edge["source_tree_index"], edge["target_tree_index"]): edge
        for edge in coherence["edge_maps"]
    }
    vertices = sorted({
        value
        for edge in coherence["edge_maps"]
        for value in (edge["source_tree_index"], edge["target_tree_index"])
    })
    if len(vertices) != 8:
        raise AssertionError(f"expected 8 tree vertices, got {len(vertices)}")

    basis_by_vertex = {}
    for edge in coherence["edge_maps"]:
        source = edge["source_tree_index"]
        target = edge["target_tree_index"]
        source_words = AH407._key(edge["source_words"])
        target_words = AH407._key(edge["target_words"])
        for vertex, words in ((source, source_words), (target, target_words)):
            previous = basis_by_vertex.setdefault(vertex, words)
            if previous != words:
                raise AssertionError(
                    f"inconsistent canonical basis tuple at tree {vertex}"
                )

    undirected_edges = sorted({
        (min(source, target), max(source, target))
        for source, target in edge_by_pair
    })
    adjacency = {vertex: [] for vertex in vertices}
    for source, target in undirected_edges:
        adjacency[source].append(target)
        adjacency[target].append(source)
    for vertex in vertices:
        adjacency[vertex].sort()

    root = 0
    parent = {root: None}
    queue = deque([root])
    tree_edges = set()
    while queue:
        current = queue.popleft()
        for nxt in adjacency[current]:
            if nxt not in parent:
                parent[nxt] = current
                tree_edges.add((min(current, nxt), max(current, nxt)))
                queue.append(nxt)
    if len(parent) != len(vertices):
        raise AssertionError("exchange graph is disconnected")

    root_basis = basis_by_vertex[root]
    rooted_paths = {
        root: {
            "vertices": [root],
            "path": [],
            "move_count": 0,
            "basis_words": [list(word) for word in root_basis],
        }
    }
    rooted_states = {root: root_basis}

    for vertex in sorted(vertices):
        if vertex == root:
            continue
        chain = []
        cursor = vertex
        while cursor != root:
            predecessor = parent[cursor]
            chain.append((predecessor, cursor))
            cursor = predecessor
        chain.reverse()

        state = root_basis
        operations = []
        route = [root]
        for source, target in chain:
            pair = (min(source, target), max(source, target))
            edge = edge_by_pair.get(pair)
            if edge is None:
                raise AssertionError(f"missing edge map for tree edge {pair}")
            path = _oriented_path(edge, source, target)
            for operation in path:
                state = AH407._apply_move(state, operation)
            operations.extend(path)
            route.append(target)
        if state != basis_by_vertex[vertex]:
            raise AssertionError(f"rooted transport failed at tree {vertex}")
        rooted_states[vertex] = state
        rooted_paths[vertex] = {
            "vertices": route,
            "path": operations,
            "move_count": len(operations),
            "basis_words": [list(word) for word in state],
        }

    edge_comparisons = []
    for pair, edge in sorted(edge_by_pair.items()):
        source, target = pair
        direct_state = basis_by_vertex[source]
        for operation in edge["path"]:
            direct_state = AH407._apply_move(direct_state, operation)
        if direct_state != rooted_states[target]:
            raise AssertionError(
                f"direct edge {source}->{target} disagrees with rooted atlas"
            )

        composed_state = root_basis
        for operation in rooted_paths[source]["path"] + edge["path"]:
            composed_state = AH407._apply_move(composed_state, operation)
        if composed_state != rooted_states[target]:
            raise AssertionError(
                f"root-to-source plus edge {source}->{target} disagrees with root-to-target"
            )
        edge_comparisons.append({
            "source_tree_index": source,
            "target_tree_index": target,
            "direct_edge_moves": len(edge["path"]),
            "root_to_source_moves": rooted_paths[source]["move_count"],
            "root_to_target_moves": rooted_paths[target]["move_count"],
            "direct_edge_matches_rooted_atlas": True,
        })

    return {
        "root_tree_index": root,
        "vertices": len(vertices),
        "undirected_edges": len(undirected_edges),
        "rooted_spanning_tree_edges": len(tree_edges),
        "non_tree_edges": len(undirected_edges) - len(tree_edges),
        "rooted_transports_verified": len(rooted_paths),
        "directed_edge_compatibility_checks": len(edge_comparisons),
        "all_rooted_transports_reach_canonical_bases": True,
        "all_edges_agree_with_rooted_atlas": all(
            item["direct_edge_matches_rooted_atlas"] for item in edge_comparisons
        ),
        "rooted_paths": [
            {
                "tree_index": vertex,
                **rooted_paths[vertex],
            }
            for vertex in sorted(rooted_paths)
        ],
        "edge_comparisons": edge_comparisons,
        "scope": (
            "Constructs one deterministic root-to-tree Nielsen transport for each "
            "of the eight canonical tree bases, then checks all 18 directed edge "
            "maps against this rooted atlas as exact reduced free-word tuples. "
            "This is a finite path-independence certificate for the examined "
            "exchange graph, not a presentation of Aut(F5) or a general theorem."
        ),
    }


if __name__ == "__main__":
    print(verify())
