#!/usr/bin/env python3
"""AH.7.403: certify connector-route changes under elementary graph-tree exchanges."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH401 = _load("verify_stage583cz3ah7_401_all_graph_tree_maps.py", "ah7403_401")
AH402 = _load("verify_stage583cz3ah7_402_tree_exchange_graph.py", "ah7403_402")
AH394 = AH401.AH394


def _edge_path(target, parent, parent_edge):
    return [edge for _u, _v, edge in AH394._graph_route(target, parent, parent_edge)]


def _validate_route(root, target, route, gluings):
    current = root
    for edge_index in route:
        edge = gluings[edge_index]
        endpoints = (edge["left"], edge["right"])
        if current == endpoints[0]:
            current = endpoints[1]
        elif current == endpoints[1]:
            current = endpoints[0]
        else:
            raise AssertionError(
                f"route is discontinuous at vertex {current} on gluing {edge_index}"
            )
    if current != target:
        raise AssertionError(f"route ends at {current}, expected {target}")


def _tree_path_between(start, finish, tree, gluings, vertex_count):
    adjacency = {v: [] for v in range(vertex_count)}
    for edge_index in tree:
        edge = gluings[edge_index]
        u, v = edge["left"], edge["right"]
        adjacency[u].append((v, edge_index))
        adjacency[v].append((u, edge_index))
    parent = {start: None}
    queue = [start]
    for current in queue:
        if finish in parent:
            break
        for nxt, edge_index in adjacency[current]:
            if nxt not in parent:
                parent[nxt] = (current, edge_index)
                queue.append(nxt)
    if finish not in parent:
        raise AssertionError("tree path between exchanged-edge endpoints not found")
    path = []
    current = finish
    while current != start:
        previous, edge_index = parent[current]
        path.append(edge_index)
        current = previous
    return list(reversed(path))


def verify():
    surfaces, gluings = AH401.AH386._graph_fixture()
    graph = AH402.verify()
    trees = [set(tree) for tree in graph["maximal_trees"]]
    root = 0
    exchange_records = []
    for exchange in graph["elementary_exchanges"]:
        i, j = exchange["source_tree"], exchange["target_tree"]
        source, target = trees[i], trees[j]
        removed, added = exchange["removed_edge"], exchange["added_edge"]
        if source - target != {removed} or target - source != {added}:
            raise AssertionError("exchange record does not describe a single-edge swap")
        u, v = gluings[added]["left"], gluings[added]["right"]
        fundamental_path = _tree_path_between(u, v, source, gluings, len(surfaces))
        if removed not in fundamental_path:
            raise AssertionError("removed edge is not on the fundamental cycle")
        fundamental_cycle = set(fundamental_path) | {added}
        if len(fundamental_cycle) != len(fundamental_path) + 1:
            raise AssertionError("fundamental cycle contains a repeated edge")

        source_routes = {}
        target_routes = {}
        for vertex in range(len(surfaces)):
            _, source_parent, source_parent_edge = AH394._graph_tree_and_routes(
                len(surfaces), gluings, source
            )
            _, target_parent, target_parent_edge = AH394._graph_tree_and_routes(
                len(surfaces), gluings, target
            )
            p = _edge_path(vertex, source_parent, source_parent_edge)
            q = _edge_path(vertex, target_parent, target_parent_edge)
            _validate_route(root, vertex, p, gluings)
            _validate_route(root, vertex, q, gluings)
            source_routes[vertex] = p
            target_routes[vertex] = q
        changed_vertices = [
            vertex for vertex in range(len(surfaces))
            if source_routes[vertex] != target_routes[vertex]
        ]
        exchange_records.append({
            "source_tree_index": i,
            "target_tree_index": j,
            "removed_edge": removed,
            "added_edge": added,
            "added_edge_endpoints": [u, v],
            "fundamental_cycle_edges": sorted(fundamental_cycle),
            "removed_edge_on_fundamental_cycle": True,
            "all_source_and_target_connector_routes_valid": True,
            "changed_root_connector_vertices": changed_vertices,
            "source_routes": {str(k): v for k, v in source_routes.items()},
            "target_routes": {str(k): v for k, v in target_routes.items()},
        })

    if len(exchange_records) != 18:
        raise AssertionError(f"expected 18 route-transport certificates, got {len(exchange_records)}")
    return {
        "maximal_tree_count": len(trees),
        "elementary_exchange_count": len(exchange_records),
        "all_exchanges_are_single_edge_swaps": True,
        "all_added_edges_create_fundamental_cycles": True,
        "all_removed_edges_lie_on_their_fundamental_cycles": True,
        "all_root_connector_routes_recomputed_and_validated": True,
        "exchange_route_certificates": exchange_records,
        "scope": (
            "Combinatorial connector paths in the fixed AH.386 four-vertex/five-edge "
            "gluing multigraph. These are not yet Nielsen transformations of the "
            "118-generator group presentations and do not certify alternate-tree "
            "presentation inverses."
        ),
    }


if __name__ == "__main__":
    print(verify())
