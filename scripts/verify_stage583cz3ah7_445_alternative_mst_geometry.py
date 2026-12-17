#!/usr/bin/env python3
"""AH.7.445: reclassify the fixed residual census against the alternate primary MST."""
import importlib.util
from collections import Counter, defaultdict, deque
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH429 = _load("ah7445_429", "verify_stage583cz3ah7_429_interaction_residuals.py")
AH420 = _load("ah7445_420", "verify_stage583cz3ah7_420_mst_cycle_profiles.py")
AH421 = _load("ah7445_421", "verify_stage583cz3ah7_421_lexicographic_mst_selection.py")

# Unify the dependency graph loaded transitively by AH.429 -> AH.428 ->
# AH.425/AH.427. Without this wiring, the same AH.411/AH.414 inputs and the
# same exhaustive perturbation censuses are recomputed by duplicate module
# instances. The shared objects preserve the exact algorithms and outputs.
AH428 = AH429.AH428
AH428.AH425.AH420 = AH420
AH428.AH425.AH421 = AH421
AH428.AH427.AH425 = AH428.AH425
AH428.AH427.AH420 = AH420
AH428.AH427.AH421 = AH421
AH421.AH420 = AH420

# Memoize deterministic, expensive stages for the lifetime of this process.
# In particular AH.425 and AH.427 are each consumed by AH.428, while AH.420
# feeds both the selector and the alternative-tree lookup.
AH420.verify = lru_cache(maxsize=1)(AH420.verify)
AH421.verify = lru_cache(maxsize=1)(AH421.verify)
AH428.AH425.verify = lru_cache(maxsize=1)(AH428.AH425.verify)
AH428.AH427.verify = lru_cache(maxsize=1)(AH428.AH427.verify)
AH428.verify = lru_cache(maxsize=1)(AH428.verify)
AH429.verify = lru_cache(maxsize=1)(AH429.verify)
VERTICES = tuple(range(8))


def normalize_edge(edge):
    return tuple(sorted(map(int, edge)))


def normalize_pair(pair):
    return tuple(sorted(normalize_edge(edge) for edge in pair))


def alternative_primary_tree():
    selected = {normalize_edge(e) for e in AH421.verify()["selected_tree_edges"]}
    profiles = AH420.verify()["profiles"]
    primary_trees = [
        {normalize_edge(e) for e in profile["tree_edges"]}
        for profile in profiles
    ]
    alternatives = [tree for tree in primary_trees if tree != selected]
    if len(primary_trees) != 2 or len(alternatives) != 1:
        raise AssertionError("expected exactly one alternative among the two primary MSTs")
    return alternatives[0]


def tree_adjacency(tree_edges):
    adjacency = {v: [] for v in VERTICES}
    for a, b in tree_edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    return adjacency


def tree_path(adjacency, start, goal):
    previous = {start: None}
    queue = deque([start])
    while queue:
        vertex = queue.popleft()
        if vertex == goal:
            break
        for nxt in adjacency[vertex]:
            if nxt not in previous:
                previous[nxt] = vertex
                queue.append(nxt)
    if goal not in previous:
        raise ValueError("candidate tree is disconnected")
    path = []
    cursor = goal
    while cursor is not None:
        path.append(cursor)
        cursor = previous[cursor]
    return list(reversed(path))


def path_edges(path):
    return {normalize_edge(edge) for edge in zip(path, path[1:])}


def pair_geometry(pair, tree_edges):
    tree_edges = {normalize_edge(edge) for edge in tree_edges}
    adjacency = tree_adjacency(tree_edges)
    a, b = normalize_pair(pair)
    a_tree, b_tree = a in tree_edges, b in tree_edges

    if a_tree and b_tree:
        distances = [
            len(tree_path(adjacency, u, v)) - 1
            for u in a for v in b
        ]
        return {"type": "tree_tree", "minimum_endpoint_tree_distance": min(distances)}

    if a_tree != b_tree:
        chord, tree_edge = (b, a) if a_tree else (a, b)
        path = tree_path(adjacency, chord[0], chord[1])
        ordered = [normalize_edge(edge) for edge in zip(path, path[1:])]
        position = ordered.index(tree_edge) if tree_edge in ordered else None
        return {
            "type": "chord_tree",
            "fundamental_cycle_length": len(ordered) + 1,
            "tree_edge_on_fundamental_cycle": position is not None,
            "tree_edge_position_from_chord_endpoint": position,
            "distance_to_nearest_chord_endpoint": (
                min(position, len(ordered) - 1 - position) if position is not None else None
            ),
        }

    cycle_a = path_edges(tree_path(adjacency, a[0], a[1])) | {a}
    cycle_b = path_edges(tree_path(adjacency, b[0], b[1])) | {b}
    vertices_a = {v for edge in cycle_a for v in edge}
    vertices_b = {v for edge in cycle_b for v in edge}
    return {
        "type": "chord_chord",
        "cycle_a_length": len(cycle_a),
        "cycle_b_length": len(cycle_b),
        "shared_cycle_edges": len(cycle_a & cycle_b),
        "shared_cycle_vertices": len(vertices_a & vertices_b),
    }


def cross_tabulate(records, geometry_for_pair):
    result = {
        kind: {
            "pair_count": 0,
            "scenario_count": 0,
            "state_counts": {"none": 0, "primary_only": 0, "secondary_only": 0, "both": 0},
            "primary_nonzero_scenarios": 0,
            "secondary_nonzero_scenarios": 0,
            "union_nonzero_scenarios": 0,
            "affected_pairs": 0,
        }
        for kind in ("tree_tree", "chord_tree", "chord_chord")
    }
    pairs_by_type = defaultdict(set)
    affected_pairs_by_type = defaultdict(set)

    for row in records:
        pair = normalize_pair(row["edges"])
        geometry = geometry_for_pair(pair)
        kind = geometry["type"]
        primary = row["mst_cost_interaction"] != 0
        secondary = row["secondary_interaction"] != 0
        state = (
            "both" if primary and secondary else
            "primary_only" if primary else
            "secondary_only" if secondary else "none"
        )
        item = result[kind]
        item["scenario_count"] += 1
        item["state_counts"][state] += 1
        item["primary_nonzero_scenarios"] += int(primary)
        item["secondary_nonzero_scenarios"] += int(secondary)
        item["union_nonzero_scenarios"] += int(primary or secondary)
        pairs_by_type[kind].add(pair)
        if primary or secondary:
            affected_pairs_by_type[kind].add(pair)

    for kind, item in result.items():
        item["pair_count"] = len(pairs_by_type[kind])
        item["affected_pairs"] = len(affected_pairs_by_type[kind])
        if sum(item["state_counts"].values()) != item["scenario_count"]:
            raise AssertionError("four-state partition does not conserve scenarios")
    return result


def verify():
    selected = {normalize_edge(e) for e in AH421.verify()["selected_tree_edges"]}
    alternative = alternative_primary_tree()
    if len(alternative) != 7 or len(tree_path(tree_adjacency(alternative), 0, 7)) < 2:
        raise AssertionError("alternative primary minimizer is not a spanning tree")
    if len(selected ^ alternative) != 2:
        raise AssertionError("the two primary MSTs should differ by one exchange")

    residuals = AH429.verify()
    records = residuals["records"]
    summaries = cross_tabulate(
        records,
        lambda pair: pair_geometry(pair, alternative),
    )
    if sum(x["pair_count"] for x in summaries.values()) != 153:
        raise AssertionError("pair classes must partition the 153 edge pairs")
    if sum(x["scenario_count"] for x in summaries.values()) != len(records):
        raise AssertionError("pair classes must conserve all valid scenarios")
    if len(records) != 578:
        raise AssertionError("unexpected residual-census size")

    return {
        "selected_lexicographic_tree": [list(e) for e in sorted(selected)],
        "alternative_primary_tree": [list(e) for e in sorted(alternative)],
        "tree_exchange_symmetric_difference": [list(e) for e in sorted(selected ^ alternative)],
        "candidate_scenarios": residuals["candidate_scenarios"],
        "excluded_scenarios": residuals["excluded_scenarios"],
        "valid_scenarios": len(records),
        "distinct_pairs": 153,
        "nonzero_scenarios": sum(x["union_nonzero_scenarios"] for x in summaries.values()),
        "classes": summaries,
        "interpretation": (
            "This is a reclassification of the same fixed residual records under the other "
            "primary minimum spanning tree. Residual values and lexicographic outcomes are "
            "not recomputed. It tests dependence of the geometric labels on the selected "
            "primary minimizer; it is not a probability model, causal claim, topological "
            "invariant, or universal statement."
        ),
    }


if __name__ == "__main__":
    print(verify())
