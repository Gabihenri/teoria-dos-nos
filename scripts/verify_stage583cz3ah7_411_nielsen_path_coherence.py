#!/usr/bin/env python3
"""AH.7.411: coherence of full source-to-target Nielsen maps on the tree graph."""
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
AH405 = AH406.AH405
AH404 = AH406.AH404


def _matrix_lift_operations(reduction_operations):
    """Translate the exact AH.406 inverse row-reduction lift into Nielsen moves."""
    result = []
    for operation in reversed(reduction_operations):
        kind = operation["kind"]
        if kind == "swap":
            result.append({"kind": "swap", "i": operation["i"], "j": operation["j"]})
        elif kind == "sign":
            result.append({"kind": "invert", "i": operation["i"]})
        else:
            result.append({
                "kind": "right_multiply",
                "target": operation["target"],
                "source": operation["source"],
                "power": -operation["multiple"],
            })
    return result


def verify():
    base = AH404.verify()
    lifted = AH406.verify()
    candidate_by_pair = {
        (item["source_tree_index"], item["target_tree_index"]): item
        for item in lifted["transitions"]
    }
    graph = AH404.AH402.verify()
    records = {
        tuple(record["tree_edges"]): record
        for record in AH404.AH401.verify()["tree_records"]
    }
    data = base["tree_abelianization_data"]
    certificates = AH410.verify()["certificates"]
    transitions = {
        (item["source_tree_index"], item["target_tree_index"]): item
        for item in base["adjacent_transition_data"]
    }
    certificate_by_pair = {
        (item["source_tree_index"], item["target_tree_index"]): item
        for item in certificates
    }

    edges = {}
    adjacency = defaultdict(list)
    for pair, transition in transitions.items():
        source_tree = tuple(sorted(graph["maximal_trees"][pair[0]]))
        target_tree = tuple(sorted(graph["maximal_trees"][pair[1]]))
        source_record, target_record = records[source_tree], records[target_tree]
        source_names = source_record["survivor_names"]
        target_names = target_record["survivor_names"]
        source_words = [
            tuple(source_record["survivor_cellular_images"][name])
            for name in source_names
        ]
        target_words = [
            tuple(target_record["survivor_cellular_images"][name])
            for name in target_names
        ]
        source_matrix = data[str(list(source_tree))]["abelianization_matrix_rows"]
        target_matrix = data[str(list(target_tree))]["abelianization_matrix_rows"]
        relative = AH405._matmul(
            target_matrix, AH405._inverse_unimodular(source_matrix)
        )
        reduction = AH405._factor_row_operations(relative)
        lift_path = _matrix_lift_operations(reduction)
        candidate = AH406._candidate_lift(source_words, reduction)
        candidate_record = candidate_by_pair[pair]
        if AH407._key(candidate) != AH407._key(candidate_record["candidate_words"]):
            raise AssertionError(f"matrix lift does not reproduce AH.406 candidate on {pair}")
        if AH407._key(candidate_record["target_words"]) != AH407._key(target_words):
            raise AssertionError(f"AH.406 target tuple disagrees with canonical tree basis on {pair}")
        cert_path = certificate_by_pair[pair]["path"]
        full_path = lift_path + cert_path
        state = AH407._key(source_words)
        for operation in full_path:
            state = AH407._apply_move(state, operation)
        if state != AH407._key(target_words):
            raise AssertionError(f"full source-to-target replay failed on {pair}")
        edges[pair] = {
            "source_words": AH407._key(source_words),
            "target_words": AH407._key(target_words),
            "path": full_path,
            "matrix_lift_moves": len(lift_path),
            "candidate_to_target_moves": len(cert_path),
        }
        adjacency[pair[0]].append(pair[1])

    vertices = sorted({v for pair in edges for v in pair})
    if any(source >= target for source, target in edges):
        raise AssertionError("expected the indexed AH.402 orientation to be acyclic");
    path_counts = defaultdict(int)
    endpoint_states = defaultdict(set)
    paths_examined = 0
    edge_compositions_checked = 0
    max_path_edges = 0

    def walk(start, current, state, route):
        nonlocal paths_examined, edge_compositions_checked, max_path_edges
        for nxt in sorted(adjacency[current]):
            edge = edges[(current, nxt)]
            if state is None:
                state = edge["source_words"]
            if state != edge["source_words"]:
                raise AssertionError(
                    f"canonical basis mismatch before edge {current}->{nxt} "
                    f"along route {route}"
                )
            next_state = state
            for operation in edge["path"]:
                next_state = AH407._apply_move(next_state, operation)
            if next_state != edge["target_words"]:
                raise AssertionError(f"composed edge replay failed on {current}->{nxt}")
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
            "directed_paths": count,
            "unique_endpoint_tuple": len(endpoint_states[pair]) == 1,
        }
        for pair, count in sorted(path_counts.items())
    ]
    return {
        "directed_edges": len(edges),
        "vertices": len(vertices),
        "full_edge_maps_verified": len(edges),
        "composed_paths_examined": paths_examined,
        "edge_compositions_checked": edge_compositions_checked,
        "source_target_pairs_reached": len(pairs),
        "pairs_with_multiple_routes": sum(x["directed_paths"] > 1 for x in pairs),
        "all_routes_agree_exactly": not ambiguous,
        "maximum_edges_in_route": max_path_edges,
        "pairs": pairs,
        "edge_maps": [
            {
                "source_tree_index": pair[0],
                "target_tree_index": pair[1],
                "matrix_lift_moves": edge["matrix_lift_moves"],
                "candidate_to_target_moves": edge["candidate_to_target_moves"],
                "move_count": len(edge["path"]),
                "source_words": [list(word) for word in edge["source_words"]],
                "target_words": [list(word) for word in edge["target_words"]],
                "path": edge["path"],
            }
            for pair, edge in sorted(edges.items())
        ],
        "scope": (
            "Each edge map includes both stages: the AH.406 matrix-factorization lift "
            "from the canonical source-tree tuple to its candidate tuple, followed by "
            "the AH.410 Nielsen certificate from that candidate to the canonical target "
            "tuple. All directed routes are composed and compared as reduced free-word "
            "tuples. This is a finite coherence check for the examined graph only."
        ),
    }


if __name__ == "__main__":
    print(verify())
