#!/usr/bin/env python3
"""AH.7.458: compare weighted-graph automorphism edge orbits with AH.456 responses."""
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
    for image in permutations(vertices):
        mapping = dict(zip(vertices, image))
        preserved = True
        for (a, b), weight in weights.items():
            target = _edge(mapping[a], mapping[b])
            if weights.get(target) != weight:
                preserved = False
                break
        if preserved:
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


def _class_map(groups):
    result = {}
    for group_index, group in enumerate(groups):
        for raw_edge in group["edges"]:
            edge = _edge(*raw_edge)
            if edge in result:
                raise AssertionError(f"edge {edge} appears in multiple response classes")
            result[edge] = group_index
    return result


def verify():
    vertices, weights, baseline, _ = AH456._baseline()
    census = AH456.verify()
    automorphisms = _weighted_automorphisms(vertices, weights)
    orbits = _edge_orbits(tuple(sorted(weights)), automorphisms)
    numeric_map = _class_map(census["numeric_response_classes"])
    complete_map = _class_map(census["complete_response_classes"])

    if set(numeric_map) != set(weights) or set(complete_map) != set(weights):
        raise AssertionError("response classes do not partition the graph edges")

    orbit_rows = []
    for orbit in orbits:
        numeric_ids = sorted({numeric_map[edge] for edge in orbit})
        complete_ids = sorted({complete_map[edge] for edge in orbit})
        if len(numeric_ids) != 1:
            raise AssertionError(
                "weighted-graph automorphism orbit split across numeric response classes"
            )
        orbit_rows.append({
            "edges": [list(edge) for edge in orbit],
            "orbit_size": len(orbit),
            "numeric_response_class": numeric_ids[0],
            "complete_response_classes": complete_ids,
            "complete_class_count": len(complete_ids),
        })

    numeric_rows = []
    for class_index, group in enumerate(census["numeric_response_classes"]):
        members = [_edge(*raw) for raw in group["edges"]]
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
        "numeric_response_class_count": census["numeric_class_count"],
        "complete_response_class_count": census["complete_class_count"],
        "numeric_classes_as_unions_of_automorphism_orbits": numeric_rows,
        "baseline": {
            "mst_cost": baseline["mst_cost"],
            "mst_count": baseline["mst_count"],
            "secondary_minimum": baseline["secondary_minimum"],
            "secondary_minimizer_count": baseline["secondary_minimizer_count"],
        },
        "interpretation_limit": (
            "This tests automorphisms of the specific weighted finite graph and "
            "equivariance of the finite perturbation-response signatures. It does "
            "not establish graph equivalence beyond the weighted graph, nor any "
            "knot/link equivalence or topological invariant."
        ),
    }


if __name__ == "__main__":
    print(verify())
