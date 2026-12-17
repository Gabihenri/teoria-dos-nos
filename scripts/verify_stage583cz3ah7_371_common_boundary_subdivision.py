#!/usr/bin/env python3
"""AH.7.371: construct a combinatorial common subdivision before boundary sewing.

The subdivision is uniform along each edge of a selected boundary cycle.
For cycle lengths n and m, the least common target length is lcm(n,m).
This is a combinatorial parametrization; it does not encode metric arclength.
"""
from math import lcm
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_stage583cz3ah7_370_oriented_cellular_sewing import (
    glue_cellulations,
    validate_surface,
)


def subdivide_selected_boundary(surface, selected_cycle, target_length):
    validate_surface(surface)
    if selected_cycle not in surface["boundary_cycles"]:
        raise ValueError("selected cycle must be a declared boundary component")
    n = len(selected_cycle)
    if not isinstance(target_length, int) or target_length < n or target_length % n:
        raise ValueError("target length must be a positive multiple of boundary length")
    factor = target_length // n

    result = {
        "vertices": list(surface["vertices"]),
        "edges": dict(surface["edges"]),
        "faces": [list(face) for face in surface["faces"]],
        "boundary_cycles": [list(cycle) for cycle in surface["boundary_cycles"]],
    }
    selected_index = surface["boundary_cycles"].index(selected_cycle)
    if factor == 1:
        return result, result["boundary_cycles"][selected_index]

    split_map = {}
    for eid, _ in selected_cycle:
        if eid in split_map:
            raise ValueError("selected boundary cycle repeats an edge")
        u, v = result["edges"].pop(eid)
        new_vertices = [f"{eid}__subvertex_{i}" for i in range(1, factor)]
        new_edges = [f"{eid}__subedge_{i}" for i in range(factor)]
        if set(new_vertices) & set(result["vertices"]):
            raise ValueError("generated subdivision vertex identifier collision")
        if set(new_edges) & set(result["edges"]):
            raise ValueError("generated subdivision edge identifier collision")
        result["vertices"].extend(new_vertices)
        chain_vertices = [u] + new_vertices + [v]
        for i, new_eid in enumerate(new_edges):
            result["edges"][new_eid] = (chain_vertices[i], chain_vertices[i + 1])
        split_map[eid] = new_edges

    def rewrite_walk(walk):
        rewritten = []
        for eid, sign in walk:
            if eid not in split_map:
                rewritten.append((eid, sign))
            elif sign == 1:
                rewritten.extend((piece, 1) for piece in split_map[eid])
            else:
                rewritten.extend((piece, -1) for piece in reversed(split_map[eid]))
        return rewritten

    result["faces"] = [rewrite_walk(face) for face in result["faces"]]
    result["boundary_cycles"] = [rewrite_walk(cycle) for cycle in result["boundary_cycles"]]
    validate_surface(result)
    return result, result["boundary_cycles"][selected_index]


def common_boundary_subdivision(A, cycle_a, B, cycle_b, target_length=None):
    validate_surface(A)
    validate_surface(B)
    if cycle_a not in A["boundary_cycles"] or cycle_b not in B["boundary_cycles"]:
        raise ValueError("selected cycles must be declared boundary components")
    minimal_target = lcm(len(cycle_a), len(cycle_b))
    target = minimal_target if target_length is None else target_length
    if (not isinstance(target, int) or target < minimal_target
            or target % len(cycle_a) or target % len(cycle_b)):
        raise ValueError("target length must be a common multiple of both boundary lengths")
    A2, ca2 = subdivide_selected_boundary(A, cycle_a, target)
    B2, cb2 = subdivide_selected_boundary(B, cycle_b, target)
    return A2, ca2, B2, cb2, target


def glue_with_common_subdivision(A, cycle_a, B, cycle_b, offset=0, target_length=None):
    A2, ca2, B2, cb2, target = common_boundary_subdivision(
        A, cycle_a, B, cycle_b, target_length=target_length
    )
    result = glue_cellulations(A2, B2, ca2, cb2, offset=offset)
    result["common_subdivision_length"] = target
    result["subdivision_factors"] = {
        "A": target // len(cycle_a),
        "B": target // len(cycle_b),
    }
    return result


def square_disk(prefix):
    vertices = [f"{prefix}v{i}" for i in range(4)]
    edges = {f"{prefix}e{i}": (vertices[i], vertices[(i + 1) % 4]) for i in range(4)}
    cycle = [(f"{prefix}e{i}", 1) for i in range(4)]
    return {"vertices": vertices, "edges": edges, "faces": [cycle], "boundary_cycles": [cycle]}


def triangle_disk(prefix):
    vertices = [f"{prefix}v{i}" for i in range(3)]
    edges = {f"{prefix}e{i}": (vertices[i], vertices[(i + 1) % 3]) for i in range(3)}
    cycle = [(f"{prefix}e{i}", 1) for i in range(3)]
    return {"vertices": vertices, "edges": edges, "faces": [cycle], "boundary_cycles": [cycle]}


def verify():
    square = square_disk("sq")
    triangle = triangle_disk("tr")
    result = glue_with_common_subdivision(
        square, square["boundary_cycles"][0],
        triangle, triangle["boundary_cycles"][0],
    )
    assert result["common_subdivision_length"] == 12
    assert result["subdivision_factors"] == {"A": 3, "B": 4}
    assert (result["vertices"], result["edges"], result["faces"],
            result["boundary_components"], result["euler_characteristic"],
            result["genus"]) == (12, 12, 2, 0, 2, 0)
    return {
        "square_plus_triangle": {
            key: result[key] for key in
            ("vertices", "edges", "faces", "boundary_components",
             "euler_characteristic", "genus", "common_subdivision_length",
             "subdivision_factors")
        },
        "scope": "uniform combinatorial subdivision and oriented cellular sewing; no metric parametrization",
    }


if __name__ == "__main__":
    print(verify())
