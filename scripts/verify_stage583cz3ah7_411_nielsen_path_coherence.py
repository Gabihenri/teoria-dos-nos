#!/usr/bin/env python3
"""AH.7.411: coherence of composed Nielsen certificates across the tree graph."""
import importlib.util
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH410 = _load("ah7410", "verify_stage583cz3ah7_410_global_nielsen_certificates.py")
AH407 = AH410.AH407
AH406 = AH410.AH406


def verify():
    base = AH406.verify()
    certificates = AH410.verify()["certificates"]
    edges = {}
    adjacency = defaultdict(list)
    for transition, certificate in zip(base["transitions"], certificates):
        pair = (transition["source_tree_index"], transition["target_tree_index"])
        if pair in edges:
            raise AssertionError(f"duplicate directed edge {pair}")
        edges[pair] = (transition, certificate)
        adjacency[pair[0]].append(pair[1])

    vertices = sorted({v for edge in edges for v in edge})
    path_counts = defaultdict(int)
    endpoint_states = defaultdict(set)
    paths_examined = 0
    edge_compositions_checked = 0
    max_path_edges = 0

    def walk(start, current, state, route):
        nonlocal paths_examined, edge_compositions_checked, max_path_edges
        for nxt in sorted(adjacency[current]):
            transition, certificate = edges[(current, nxt)]
            source_words = AH407._key(transition["candidate_words"])
            target_words = AH407._key(transition["target_words"])
            if state is None:
                state = source_words
            if state != source_words:
                raise AssertionError(
                    f"intermediate tuple mismatch before edge {current}->{nxt} "
                    f"along route {route}"
                )
            next_state = state
            for operation in certificate["path"]:
                next_state = AH407._apply_move(next_state, operation)
            if next_state != target_words:
                raise AssertionError(f"edge replay failed on {current}->{nxt}")
            edge_compositions_checked += 1
            next_route = route + [nxt]
            paths_examined += 1
            pair = (start, nxt)
            path_counts[pair] += 1
            endpoint_states[pair].add(next_state)
            max_path_edges = max(max_path_edges, len(next_route))
            walk(start, nxt, next_state, next_route)

    for start in vertices:
        walk(start, start, None, [start])

    ambiguous = {
        f"{a}->{b}": len(states)
        for (a, b), states in endpoint_states.items()
        if len(states) != 1
    }
    if ambiguous:
        raise AssertionError(f"composed paths disagree on endpoint tuples: {ambiguous}")

    pairs = [
        {
            "source_tree_index": pair[0],
            "target_tree_index": pair[1],
            "distinct_directed_paths": count,
            "unique_endpoint_tuple": len(endpoint_states[pair]) == 1,
        }
        for pair, count in sorted(path_counts.items())
    ]
    return {
        "directed_edges": len(edges),
        "vertices": len(vertices),
        "composed_paths_examined": paths_examined,
        "edge_compositions_checked": edge_compositions_checked,
        "source_target_pairs_reached": len(pairs),
        "pairs_with_multiple_routes": sum(x["distinct_directed_paths"] > 1 for x in pairs),
        "all_routes_agree_exactly": not ambiguous,
        "maximum_number_of_edges_in_route": max_path_edges,
        "pairs": pairs,
        "scope": (
            "Checks every directed path in the finite AH.406 transition DAG using the "
            "AH.410 Nielsen certificates. Each edge must start at the exact intermediate "
            "tuple produced by the preceding edge, and all routes with the same endpoints "
            "must produce the same reduced free-word tuple. This is a finite coherence "
            "check for the examined graph, not a classification of all presentations."
        ),
    }


if __name__ == "__main__":
    print(verify())
