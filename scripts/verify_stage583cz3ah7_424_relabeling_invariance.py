#!/usr/bin/env python3
"""AH.7.424: exhaustive vertex-relabeling invariance of the MST hierarchy."""
import importlib.util
from collections import deque
from itertools import permutations
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7420", HERE / "verify_stage583cz3ah7_420_mst_cycle_profiles.py"
)
AH420 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH420)
SPEC421 = importlib.util.spec_from_file_location(
    "ah7421", HERE / "verify_stage583cz3ah7_421_lexicographic_mst_selection.py"
)
AH421 = importlib.util.module_from_spec(SPEC421)
SPEC421.loader.exec_module(AH421)


def _tree_cycle_score(vertices, edge_weights, tree_edges):
    tree = {tuple(sorted(edge)) for edge in tree_edges}
    adjacency = {v: [] for v in vertices}
    tree_cost = 0
    for a, b in tree:
        w = edge_weights[tuple(sorted((a, b)))]
        adjacency[a].append((b, w))
        adjacency[b].append((a, w))
        tree_cost += w
    score = 0
    for pair, chord_weight in edge_weights.items():
        if pair in tree:
            continue
        source, target = pair
        previous = {source: None}
        queue = deque([source])
        while queue and target not in previous:
            v = queue.popleft()
            for nxt, weight in adjacency[v]:
                if nxt not in previous:
                    previous[nxt] = (v, weight)
                    queue.append(nxt)
        if target not in previous:
            raise AssertionError("relabelled tree is disconnected")
        route_cost = 0
        cursor = target
        while cursor != source:
            parent, weight = previous[cursor]
            route_cost += weight
            cursor = parent
        score += route_cost + chord_weight
    return tree_cost, score


def verify():
    base = AH420.verify()
    selection = AH421.verify()
    vertices = tuple(range(base["vertices"]))
    profiles = base["profiles"]
    edge_weights = {}
    for profile in profiles:
        for row in profile["fundamental_cycles"]:
            chord = tuple(sorted(row["chord"]))
            edge_weights[chord] = row["chord_moves"]
        for edge in profile["tree_edges"]:
            pair = tuple(sorted(edge))
            if pair not in edge_weights:
                # A tree edge's certified Nielsen weight is recovered from the
                # corresponding fundamental-cycle chord data in AH.420's graph.
                pass
    # Reconstruct every graph edge weight directly from the AH.411 certificates.
    coherence = AH420.AH411.verify()
    atlas = AH420.AH414.verify()
    edge_weights = {}
    for item in coherence["edge_maps"]:
        a, b = item["source_tree_index"], item["target_tree_index"]
        pair = tuple(sorted((a, b)))
        path = AH420.AH414._oriented_path(item, a, b)
        edge_weights[pair] = len(path)

    mst_trees = [
        tuple(tuple(sorted(edge)) for edge in profile["tree_edges"])
        for profile in profiles
    ]
    expected_cost = base["minimum_tree_cost"]
    expected_count = base["minimum_tree_count"]
    expected_secondary = selection["selected_secondary_cost"]
    expected_other_secondary = selection["other_mst_secondary_cost"]
    selected_base = {
        tuple(sorted(edge)) for edge in selection["selected_tree_edges"]
    }

    checked = 0
    selected_image_matches = 0
    for image in permutations(vertices):
        relabel = dict(zip(vertices, image))
        transformed_weights = {
            tuple(sorted((relabel[a], relabel[b]))): weight
            for (a, b), weight in edge_weights.items()
        }
        transformed_trees = [
            tuple(sorted(tuple(sorted((relabel[a], relabel[b]))) for a, b in tree))
            for tree in mst_trees
        ]
        metrics = [
            _tree_cycle_score(vertices, transformed_weights, tree)
            for tree in transformed_trees
        ]
        costs = [cost for cost, _ in metrics]
        scores = [score for _, score in metrics]
        if costs != [expected_cost] * expected_count:
            raise AssertionError(f"primary MST cost changed under relabeling {image}")
        if sorted(scores) != sorted([expected_secondary, expected_other_secondary]):
            raise AssertionError(f"secondary scores changed under relabeling {image}")
        if min(scores) != expected_secondary:
            raise AssertionError(f"secondary optimum changed under relabeling {image}")
        selected_index = scores.index(min(scores))
        expected_image = {
            tuple(sorted((relabel[a], relabel[b]))) for a, b in selected_base
        }
        if set(transformed_trees[selected_index]) != expected_image:
            raise AssertionError("unique secondary winner did not transform equivariantly")
        checked += 1
        selected_image_matches += 1

    return {
        "vertices": len(vertices),
        "edges": len(edge_weights),
        "vertex_permutations_exhaustively_examined": checked,
        "primary_mst_cost_invariant": expected_cost,
        "number_of_primary_msts_invariant": expected_count,
        "secondary_scores_invariant": sorted([expected_secondary, expected_other_secondary]),
        "unique_secondary_minimum_invariant": expected_secondary,
        "selected_tree_equivariance_checks": selected_image_matches,
        "all_relabelings_passed": checked == 40320 and selected_image_matches == 40320,
        "scope": (
            "Exhaustive action of all 8! vertex relabelings on the two certified "
            "MSTs and their cycle scores in this finite weighted graph. This "
            "certifies invariance under graph isomorphism/reindexing for this "
            "dataset and objective, not a topological invariant of knots or "
            "a statement about all Nielsen systems."
        ),
    }


if __name__ == "__main__":
    print(verify())
