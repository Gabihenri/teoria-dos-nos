#!/usr/bin/env python3
"""AH.7.417: minimum Nielsen-move transports on the finite exchange graph."""
import heapq
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7414", HERE / "verify_stage583cz3ah7_414_rooted_nielsen_transport_atlas.py"
)
AH414 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH414)
AH411 = AH414.AH411
AH407 = AH414.AH407


def _inverse_operation(operation):
    result = dict(operation)
    if result["kind"] in ("left_multiply", "right_multiply"):
        result["power"] = -result["power"]
    return result


def _inverse_path(path):
    return [_inverse_operation(op) for op in reversed(path)]


def _apply(state, path):
    for operation in path:
        state = AH407._apply_move(state, operation)
    return state


def _dijkstra(adjacency, source):
    distances = {source: 0}
    previous = {}
    queue = [(0, source)]
    while queue:
        distance, vertex = heapq.heappop(queue)
        if distance != distances[vertex]:
            continue
        for neighbor, weight, edge_path in adjacency[vertex]:
            candidate = distance + weight
            if candidate < distances.get(neighbor, float("inf")):
                distances[neighbor] = candidate
                previous[neighbor] = (vertex, edge_path)
                heapq.heappush(queue, (candidate, neighbor))
    return distances, previous


def _recover_path(previous, source, target):
    if source == target:
        return [source], []
    vertices = [target]
    segments = []
    cursor = target
    while cursor != source:
        parent, segment = previous[cursor]
        segments.append(segment)
        cursor = parent
        vertices.append(cursor)
    vertices.reverse()
    segments.reverse()
    moves = []
    for segment in segments:
        moves.extend(segment)
    return vertices, moves


def _spanning_tree_route(rooted, edge_by_pair, source, target):
    """Return the unique simple source-to-target path in the rooted BFS tree."""
    source_vertices = rooted[source]["vertices"]
    target_vertices = rooted[target]["vertices"]
    common = 0
    while (
        common < min(len(source_vertices), len(target_vertices))
        and source_vertices[common] == target_vertices[common]
    ):
        common += 1
    if common == 0:
        raise AssertionError("rooted paths do not share the declared root")
    route_vertices = list(reversed(source_vertices[common - 1:]))
    route_vertices.extend(target_vertices[common:])
    operations = []
    for a, b in zip(route_vertices, route_vertices[1:]):
        edge = edge_by_pair[tuple(sorted((a, b)))]
        operations.extend(AH414._oriented_path(edge, a, b))
    return route_vertices, operations


def verify():
    atlas = AH414.verify()
    coherence = AH411.verify()
    rooted = {item["tree_index"]: item for item in atlas["rooted_paths"]}
    vertices = sorted(rooted)
    bases = {v: AH407._key(rooted[v]["basis_words"]) for v in vertices}
    root_paths = {v: rooted[v]["path"] for v in vertices}

    edge_by_pair = {}
    adjacency = {v: [] for v in vertices}
    for edge in coherence["edge_maps"]:
        source = edge["source_tree_index"]
        target = edge["target_tree_index"]
        pair = tuple(sorted((source, target)))
        if pair in edge_by_pair:
            raise AssertionError(f"duplicate exchange edge {pair}")
        edge_by_pair[pair] = edge
        forward = AH414._oriented_path(edge, source, target)
        reverse = _inverse_path(forward)
        weight = len(forward)
        if _apply(bases[source], forward) != bases[target]:
            raise AssertionError(f"edge {source}->{target} fails exact replay")
        if _apply(bases[target], reverse) != bases[source]:
            raise AssertionError(f"edge {target}->{source} inverse fails")
        adjacency[source].append((target, weight, forward))
        adjacency[target].append((source, weight, reverse))

    for vertex in vertices:
        adjacency[vertex].sort(key=lambda item: (item[0], item[1]))

    all_pairs = []
    improvement_count = 0
    tree_costs = []
    shortest_costs = []
    for source in vertices:
        distances, previous = _dijkstra(adjacency, source)
        for target in vertices:
            if target == source:
                continue
            route_vertices, shortest_path = _recover_path(previous, source, target)
            shortest_cost = distances[target]
            tree_vertices, tree_path = _spanning_tree_route(
                rooted, edge_by_pair, source, target
            )
            tree_cost = len(tree_path)
            if _apply(bases[source], shortest_path) != bases[target]:
                raise AssertionError(f"shortest route {source}->{target} misses target basis")
            if _apply(bases[target], _inverse_path(shortest_path)) != bases[source]:
                raise AssertionError(f"shortest route inverse {target}->{source} fails")
            if shortest_cost > tree_cost:
                raise AssertionError("shortest-path cost exceeds unique spanning-tree path cost")
            if shortest_cost < tree_cost:
                improvement_count += 1
            tree_costs.append(tree_cost)
            shortest_costs.append(shortest_cost)
            all_pairs.append({
                "source": source,
                "target": target,
                "vertices": route_vertices,
                "shortest_nielsen_moves": shortest_cost,
                "spanning_tree_vertices": tree_vertices,
                "spanning_tree_path_nielsen_moves": tree_cost,
                "improves_over_spanning_tree_path": shortest_cost < tree_cost,
                "exact_forward_replay": True,
                "exact_inverse_replay": True,
            })

    return {
        "objects": len(vertices),
        "undirected_exchange_edges": len(edge_by_pair),
        "ordered_nonidentity_pairs": len(all_pairs),
        "shortest_paths_verified": len(all_pairs),
        "forward_and_inverse_replays": 2 * len(all_pairs),
        "pairs_improved_over_spanning_tree_path": improvement_count,
        "sum_shortest_move_costs": sum(shortest_costs),
        "spanning_tree_path_move_costs": sum(tree_costs),
        "maximum_shortest_move_cost": max(shortest_costs),
        "all_shortest_paths_exact": True,
        "all_inverse_paths_exact": True,
        "all_shortest_costs_le_spanning_tree_path_costs": True,
        "pair_results": all_pairs,
        "scope": (
            "Computes shortest paths in the finite undirected exchange graph with "
            "edge weights equal to the number of Nielsen moves in each certified "
            "edge transport. Dijkstra is compared with the unique simple path in "
            "the AH.414 spanning tree, with common root prefixes cancelled. Exact "
            "word replay verifies all 56 ordered nonidentity pairs and inverses. "
            "This minimizes cost among paths in this graph, not "
            "among all possible Nielsen sequences in Aut(F5)."
        ),
    }


if __name__ == "__main__":
    print(verify())
