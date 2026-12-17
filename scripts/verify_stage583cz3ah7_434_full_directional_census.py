#!/usr/bin/env python3
"""AH.7.434: full directional residual census over all valid edge-pair perturbations."""
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7429_for_434", HERE / "verify_stage583cz3ah7_429_interaction_residuals.py"
)
AH429 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH429)

BASE_TREE = {
    (0, 2), (1, 3), (2, 3), (2, 4), (2, 7), (4, 5), (6, 7)
}


def normalize_edge(edge):
    return tuple(sorted(edge))


def normalize_pair(edges):
    return tuple(sorted(normalize_edge(edge) for edge in edges))


def direction_label(deltas):
    return "".join("+" if delta > 0 else "-" for delta in deltas)


def tree_path(adjacency, start, goal):
    stack = [(start, [start])]
    seen = set()
    while stack:
        node, path = stack.pop()
        if node == goal:
            return path
        if node in seen:
            continue
        seen.add(node)
        for nxt in adjacency[node]:
            if nxt not in seen:
                stack.append((nxt, path + [nxt]))
    raise ValueError("baseline tree is disconnected")


def path_edges(path):
    return {normalize_edge(pair) for pair in zip(path, path[1:])}


def tree_adjacency(tree_edges=BASE_TREE):
    adjacency = defaultdict(list)
    for a, b in tree_edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    return dict(adjacency)


ADJACENCY = tree_adjacency()


def fundamental_cycle(edge, tree_edges=BASE_TREE):
    edge = normalize_edge(edge)
    if edge in tree_edges:
        return None
    adjacency = ADJACENCY if tree_edges == BASE_TREE else tree_adjacency(tree_edges)
    path = tree_path(adjacency, edge[0], edge[1])
    return path_edges(path) | {edge}


def pair_geometry(pair, tree_edges=BASE_TREE):
    a, b = map(normalize_edge, pair)
    a_tree, b_tree = a in tree_edges, b in tree_edges
    ca = fundamental_cycle(a, tree_edges)
    cb = fundamental_cycle(b, tree_edges)

    if a_tree and b_tree:
        distances = [
            len(tree_path(ADJACENCY, u, v)) - 1
            for u in a for v in b
        ]
        return {
            "type": "tree_tree",
            "shared_endpoints": sorted(set(a) & set(b)),
            "minimum_endpoint_tree_distance": min(distances),
        }

    if a_tree != b_tree:
        chord, tree_edge, cycle = (b, a, cb) if a_tree else (a, b, ca)
        path_support = cycle - {chord}
        on_cycle = tree_edge in path_support
        if on_cycle:
            path = tree_path(ADJACENCY, chord[0], chord[1])
            ordered = [normalize_edge(pair) for pair in zip(path, path[1:])]
            position = ordered.index(tree_edge)
            distance = min(position, len(ordered) - 1 - position)
        else:
            position = None
            distance = None
        return {
            "type": "chord_tree",
            "chord": list(chord),
            "tree_edge": list(tree_edge),
            "fundamental_cycle_length": len(cycle),
            "tree_edge_on_fundamental_cycle": on_cycle,
            "tree_edge_position_from_chord_endpoint": position,
            "distance_to_nearest_chord_endpoint": distance,
        }

    overlap = ca & cb
    vertices_a = {v for edge in ca for v in edge}
    vertices_b = {v for edge in cb for v in edge}
    return {
        "type": "chord_chord",
        "cycle_a_length": len(ca),
        "cycle_b_length": len(cb),
        "shared_cycle_edges": len(overlap),
        "shared_cycle_vertices": len(vertices_a & vertices_b),
    }


def geometry_key(geometry):
    kind = geometry["type"]
    if kind == "tree_tree":
        return (kind, geometry["minimum_endpoint_tree_distance"])
    if kind == "chord_tree":
        return (
            kind,
            geometry["fundamental_cycle_length"],
            geometry["tree_edge_on_fundamental_cycle"],
            geometry["tree_edge_position_from_chord_endpoint"],
            geometry["distance_to_nearest_chord_endpoint"],
        )
    return (
        kind,
        geometry["cycle_a_length"],
        geometry["cycle_b_length"],
        geometry["shared_cycle_edges"],
        geometry["shared_cycle_vertices"],
    )


def build_full_directional_census(records):
    grouped = defaultdict(list)
    pair_geometries = {}
    for row in records:
        pair = normalize_pair(row["edges"])
        if pair not in pair_geometries:
            pair_geometries[pair] = pair_geometry(pair)
        geometry = pair_geometries[pair]
        grouped[pair].append({
            "edges": [list(edge) for edge in pair],
            "deltas": list(row["deltas"]),
            "direction": direction_label(row["deltas"]),
            "mst_cost_interaction": row["mst_cost_interaction"],
            "secondary_interaction": row["secondary_interaction"],
            "geometry": geometry_key(geometry),
            "pair_type": geometry["type"],
        })

    pair_rows = []
    geometry_groups = defaultdict(list)
    pair_type_counts = Counter()
    overall_direction_counts = Counter()
    overall_nonzero_direction_counts = Counter()
    for pair in sorted(grouped):
        rows = sorted(grouped[pair], key=lambda item: tuple(item["deltas"]))
        geometry = pair_geometries[pair]
        nonzero = [
            row for row in rows
            if row["mst_cost_interaction"] != 0 or row["secondary_interaction"] != 0
        ]
        pair_type_counts[geometry["type"]] += 1
        for row in rows:
            overall_direction_counts[row["direction"]] += 1
            if row["mst_cost_interaction"] or row["secondary_interaction"]:
                overall_nonzero_direction_counts[row["direction"]] += 1
        key = geometry_key(geometry)
        geometry_groups[key].extend(rows)
        pair_rows.append({
            "edges": [list(edge) for edge in pair],
            "geometry": key,
            "pair_type": geometry["type"],
            "valid_scenarios": len(rows),
            "nonzero_scenarios": len(nonzero),
        })

    geometry_summaries = []
    for key, rows in sorted(geometry_groups.items(), key=lambda item: repr(item[0])):
        cost = [row["mst_cost_interaction"] for row in rows]
        secondary = [row["secondary_interaction"] for row in rows]
        directions = Counter(row["direction"] for row in rows)
        nonzero_by_direction = Counter(
            row["direction"] for row in rows
            if row["mst_cost_interaction"] or row["secondary_interaction"]
        )
        geometry_summaries.append({
            "geometry": key,
            "scenario_count": len(rows),
            "direction_counts": dict(sorted(directions.items())),
            "nonzero_scenario_count": sum(nonzero_by_direction.values()),
            "nonzero_by_direction": dict(sorted(nonzero_by_direction.items())),
            "mst_cost_residual_range": [min(cost), max(cost)],
            "secondary_residual_range": [min(secondary), max(secondary)],
        })

    return {
        "valid_scenarios": sum(len(rows) for rows in grouped.values()),
        "distinct_edge_pairs": len(pair_rows),
        "pair_type_counts": dict(sorted(pair_type_counts.items())),
        "overall_direction_counts": dict(sorted(overall_direction_counts.items())),
        "overall_nonzero_direction_counts": dict(sorted(overall_nonzero_direction_counts.items())),
        "nonzero_scenarios": sum(overall_nonzero_direction_counts.values()),
        "zero_scenarios": sum(overall_direction_counts.values()) - sum(overall_nonzero_direction_counts.values()),
        "pair_profiles": pair_rows,
        "geometry_summaries": geometry_summaries,
        "scope": (
            "Exact census of all valid simultaneous +/-1 perturbations of two distinct "
            "edges in the finite AH.421 weighted graph. Geometry is defined relative to "
            "the fixed AH.421 spanning tree. Descriptive only; no causal, probabilistic, "
            "topological-invariant, or universal claim is inferred."
        ),
    }


def verify():
    residuals = AH429.verify()
    result = build_full_directional_census(residuals["records"])
    result["candidate_scenarios"] = residuals["candidate_scenarios"]
    result["excluded_scenarios"] = residuals["excluded_scenarios"]
    return result


if __name__ == "__main__":
    result = verify()
    print({
        key: value for key, value in result.items()
        if key not in {"pair_profiles", "scope"}
    })
