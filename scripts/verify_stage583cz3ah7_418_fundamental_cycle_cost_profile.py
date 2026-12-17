#!/usr/bin/env python3
"""AH.7.418: weighted Nielsen cost profile of the fundamental exchange cycles."""
import heapq
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH411 = _load("ah7411", "verify_stage583cz3ah7_411_nielsen_path_coherence.py")
AH412 = _load("ah7412", "verify_stage583cz3ah7_412_exchange_graph_cycle_basis.py")
AH414 = _load("ah7414", "verify_stage583cz3ah7_414_rooted_nielsen_transport_atlas.py")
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
        for neighbor, weight, path in adjacency[vertex]:
            candidate = distance + weight
            if candidate < distances.get(neighbor, float("inf")):
                distances[neighbor] = candidate
                previous[neighbor] = (vertex, path)
                heapq.heappush(queue, (candidate, neighbor))
    return distances, previous


def _recover(previous, source, target):
    vertices = [target]
    pieces = []
    cursor = target
    while cursor != source:
        parent, path = previous[cursor]
        pieces.append(path)
        cursor = parent
        vertices.append(cursor)
    vertices.reverse()
    operations = []
    for piece in reversed(pieces):
        operations.extend(piece)
    return vertices, operations


def verify():
    graph = AH411.verify()
    cycle_data = AH412.verify()
    atlas = AH414.verify()
    rooted = {item["tree_index"]: item for item in atlas["rooted_paths"]}
    bases = {v: AH407._key(item["basis_words"]) for v, item in rooted.items()}

    edge_by_pair = {}
    adjacency = {v: [] for v in bases}
    for edge in graph["edge_maps"]:
        source, target = edge["source_tree_index"], edge["target_tree_index"]
        pair = tuple(sorted((source, target)))
        if pair in edge_by_pair:
            raise AssertionError(f"duplicate exchange edge {pair}")
        edge_by_pair[pair] = edge
        forward = AH414._oriented_path(edge, source, target)
        reverse = _inverse_path(forward)
        weight = len(forward)
        if _apply(bases[source], forward) != bases[target]:
            raise AssertionError(f"edge replay failed {source}->{target}")
        adjacency[source].append((target, weight, forward))
        adjacency[target].append((source, weight, reverse))

    cycle_results = []
    for cycle in cycle_data["cycles"]:
        chord = tuple(cycle["chord"])
        vertices = cycle["vertices"][:-1]
        if tuple(sorted((vertices[0], vertices[-1]))) != chord:
            raise AssertionError(f"cycle vertices do not identify chord {chord}")
        tree_operations = []
        tree_cost = 0
        for source, target in zip(vertices, vertices[1:]):
            edge = edge_by_pair[tuple(sorted((source, target)))]
            path = AH414._oriented_path(edge, source, target)
            tree_operations.extend(path)
            tree_cost += len(path)
        chord_edge = edge_by_pair[chord]
        chord_path = AH414._oriented_path(chord_edge, chord[0], chord[1])
        chord_cost = len(chord_path)

        source, target = chord
        if _apply(bases[source], tree_operations) != bases[target]:
            raise AssertionError(f"tree alternative fails on fundamental cycle {chord}")
        if _apply(bases[source], chord_path) != bases[target]:
            raise AssertionError(f"chord edge fails on fundamental cycle {chord}")
        if _apply(bases[target], _inverse_path(tree_operations)) != bases[source]:
            raise AssertionError(f"tree alternative inverse fails on {chord}")
        if _apply(bases[target], _inverse_path(chord_path)) != bases[source]:
            raise AssertionError(f"chord inverse fails on {chord}")

        distances, previous = _dijkstra(adjacency, source)
        shortest_vertices, shortest_path = _recover(previous, source, target)
        shortest_cost = distances[target]
        if _apply(bases[source], shortest_path) != bases[target]:
            raise AssertionError(f"global shortest route fails on {chord}")
        if _apply(bases[target], _inverse_path(shortest_path)) != bases[source]:
            raise AssertionError(f"global shortest inverse fails on {chord}")
        if shortest_cost > min(tree_cost, chord_cost):
            raise AssertionError(f"global shortest cost is not minimal for chord {chord}")

        cycle_weight = tree_cost + chord_cost
        cycle_results.append({
            "chord": list(chord),
            "cycle_vertices": cycle["vertices"],
            "cycle_edge_count": cycle["length"],
            "tree_alternative_moves": tree_cost,
            "chord_direct_moves": chord_cost,
            "fundamental_cycle_total_moves": cycle_weight,
            "tree_minus_chord": tree_cost - chord_cost,
            "global_shortest_moves": shortest_cost,
            "global_shortest_vertices": shortest_vertices,
            "chord_is_cheaper_than_tree": chord_cost < tree_cost,
            "tree_is_cheaper_than_chord": tree_cost < chord_cost,
            "exact_tree_forward_inverse": True,
            "exact_chord_forward_inverse": True,
            "exact_global_shortest_forward_inverse": True,
        })

    if len(cycle_results) != cycle_data["cycle_space_dimension"]:
        raise AssertionError("did not analyze every fundamental cycle")
    return {
        "vertices": cycle_data["vertices"],
        "exchange_edges": cycle_data["edges"],
        "fundamental_cycles": len(cycle_results),
        "cycle_space_dimension": cycle_data["cycle_space_dimension"],
        "all_fundamental_cycles_analyzed": True,
        "all_tree_chord_and_shortest_replays_exact": True,
        "tree_cheaper_count": sum(x["tree_is_cheaper_than_chord"] for x in cycle_results),
        "chord_cheaper_count": sum(x["chord_is_cheaper_than_tree"] for x in cycle_results),
        "equal_cost_count": sum(x["tree_minus_chord"] == 0 for x in cycle_results),
        "sum_tree_alternative_moves": sum(x["tree_alternative_moves"] for x in cycle_results),
        "sum_chord_direct_moves": sum(x["chord_direct_moves"] for x in cycle_results),
        "sum_global_shortest_moves": sum(x["global_shortest_moves"] for x in cycle_results),
        "cycles": cycle_results,
        "scope": (
            "Compares, for each of the 11 fundamental cycles, the certified chord "
            "transport, the unique spanning-tree alternative, and the global "
            "weighted shortest path in the finite 18-edge exchange graph. Exact "
            "free-word replay checks each route and inverse. Conclusions are "
            "restricted to this finite graph and its recorded Nielsen paths."
        ),
    }


if __name__ == "__main__":
    print(verify())
