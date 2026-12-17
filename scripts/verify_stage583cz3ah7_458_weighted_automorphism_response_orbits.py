#!/usr/bin/env python3
"""AH.7.458: compare weighted-graph automorphism edge orbits with AH.456 responses."""
import json
from collections import defaultdict
from itertools import permutations
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7456", HERE / "verify_stage583cz3ah7_456_all_edge_response_classes.py"
)
AH456 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH456)


def _edge(a, b):
    return tuple(sorted((a, b)))


def _weighted_automorphisms(vertices, weights):
    """Return all vertex permutations preserving adjacency and every edge weight."""
    result = []
    edge_set = set(weights)
    for image in permutations(vertices):
        mapping = dict(zip(vertices, image))
        if all(
            _edge(mapping[a], mapping[b]) in edge_set
            and weights[_edge(mapping[a], mapping[b])] == weight
            for (a, b), weight in weights.items()
        ):
            result.append(mapping)
    return result


def _edge_orbits(edges, automorphisms):
    unseen = set(edges)
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {
            _edge(mapping[seed[0]], mapping[seed[1]])
            for mapping in automorphisms
        }
        if not orbit.issubset(set(edges)):
            raise AssertionError("automorphism mapped an edge outside the graph")
        orbits.append(sorted(orbit))
        unseen.difference_update(orbit)
    return sorted(orbits, key=lambda orbit: (orbit[0], len(orbit)))


def _numeric_signature(rows):
    return tuple(
        (row["delta"], row["mst_cost"], row["mst_count"],
         row["secondary_minimum"], row["secondary_minimizer_count"])
        for row in rows
    )


def _numeric_classes_from_sensitivity_identity(vertices, weights):
    """Reproduce AH.456 numeric signatures using its exact precomputed identity."""
    _, _, baseline, _ = AH456._baseline()
    records = AH456._precompute_tree_response(vertices, weights)
    by_edge = {}
    excluded = []
    for edge in sorted(weights):
        rows = []
        for delta in AH456.DELTAS:
            if weights[edge] + delta <= 0:
                excluded.append((edge, delta))
                continue
            result = AH456._enumerate_perturbation(
                vertices, weights, records, edge, delta
            )
            rows.append({"delta": delta, **result})
        by_edge[edge] = rows

    groups = defaultdict(list)
    for edge, rows in sorted(by_edge.items()):
        groups[_numeric_signature(rows)].append(edge)
    return baseline, by_edge, groups, excluded


def verify():
    vertices, weights, baseline, selected_base = AH456._baseline()
    automorphisms = _weighted_automorphisms(vertices, weights)
    orbits = _edge_orbits(tuple(sorted(weights)), automorphisms)
    _, edge_profiles, numeric_groups, excluded = (
        _numeric_classes_from_sensitivity_identity(vertices, weights)
    )

    numeric_map = {}
    for class_index, members in enumerate(
        sorted(numeric_groups.values(), key=lambda group: (group[0], len(group)))
    ):
        for edge in members:
            numeric_map[edge] = class_index
    if set(numeric_map) != set(weights):
        raise AssertionError("numeric response classes do not partition all edges")

    orbit_rows = []
    for orbit in orbits:
        numeric_ids = sorted({numeric_map[edge] for edge in orbit})
        if len(numeric_ids) != 1:
            raise AssertionError(
                "weighted-graph automorphism orbit split across numeric response classes"
            )
        orbit_rows.append({
            "edges": [list(edge) for edge in orbit],
            "orbit_size": len(orbit),
            "numeric_response_class": numeric_ids[0],
        })

    numeric_rows = []
    for class_index, members in enumerate(
        sorted(numeric_groups.values(), key=lambda group: (group[0], len(group)))
    ):
        covered_orbits = [
            index for index, orbit in enumerate(orbits)
            if set(orbit).issubset(set(members))
        ]
        partial_orbits = [
            index for index, orbit in enumerate(orbits)
            if set(orbit).intersection(members)
            and not set(orbit).issubset(set(members))
        ]
        if partial_orbits:
            raise AssertionError("numeric response class cuts through an automorphism orbit")
        numeric_rows.append({
            "numeric_response_class": class_index,
            "edges": [list(edge) for edge in members],
            "covered_automorphism_orbits": covered_orbits,
        })

    return {
        "vertices": len(vertices),
        "edges": len(weights),
        "weighted_automorphism_count": len(automorphisms),
        "edge_automorphism_orbit_count": len(orbits),
        "edge_automorphism_orbits": orbit_rows,
        "numeric_response_class_count": len(numeric_groups),
        "numeric_classes_as_unions_of_automorphism_orbits": numeric_rows,
        "admissible_perturbation_scenarios": sum(
            len(rows) for rows in edge_profiles.values()
        ),
        "excluded_nonpositive_scenarios": len(excluded),
        "baseline": {
            "mst_cost": baseline["mst_cost"],
            "mst_count": baseline["mst_count"],
            "secondary_minimum": baseline["secondary_minimum"],
            "secondary_minimizer_count": baseline["secondary_minimizer_count"],
        },
        "interpretation_limit": (
            "This tests automorphisms of the specific weighted finite graph and "
            "equivariance of the finite perturbation-response signatures. It does "
            "not establish knot/link equivalence or a topological invariant. "
            "Numeric signatures use the exact sensitivity identity with direct "
            "secondary-score recomputation, as specified in AH.456."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
