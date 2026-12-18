#!/usr/bin/env python3
"""AH.7.374: audit regularity of ribbon spines and induced boundary CW circles.

A rotation system determines a ribbon-graph thickening and its boundary
permutation. It does not, by itself, supply 2-cells filling that surface.
This audit separates regularity of the graph spine from regularity of the
1-dimensional CW structures induced on boundary circles.
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7367_regularity", ROOT / "verify_stage583cz3ah7_367_ribbon_patch_boundaries.py"
)
AH367 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH367)


def audit_ribbon_regularity(vertex_cycles, edge_pairs):
    """Return exact regularity diagnostics for a finite connected ribbon graph."""
    model = AH367.analyze_ribbon_patch(vertex_cycles, edge_pairs)
    vertex_of = {
        dart: index
        for index, cycle in enumerate(model["vertex_cycles"])
        for dart in cycle
    }
    edge_data = []
    loop_edges = []
    for edge_index, (left, right) in enumerate(edge_pairs):
        u, v = vertex_of[left], vertex_of[right]
        is_loop = u == v
        item = {
            "edge_index": edge_index,
            "darts": [left, right],
            "endpoint_vertex_indices": [u, v],
            "is_loop": is_loop,
            "closed_cell_is_interval": not is_loop,
        }
        edge_data.append(item)
        if is_loop:
            loop_edges.append(edge_index)

    boundary_data = []
    for index, cycle in enumerate(model["boundary_cycles"]):
        length = len(cycle)
        # A polygonal CW circle with one 1-cell has that cell attached at
        # both ends to the same 0-cell, so its closed cell is not an interval.
        corners = [("corner", index, i) for i in range(length)]
        sides = []
        for i, dart in enumerate(cycle):
            sides.append({
                "dart": dart,
                "tail_corner": corners[i],
                "head_corner": corners[(i + 1) % length],
                "closed_cell_is_interval": length >= 2,
            })
        boundary_data.append({
            "component_index": index,
            "darts": list(cycle),
            "length": length,
            "corner_count": length,
            "regular_circle_cw": length >= 2,
            "sides": sides,
            "obstruction": (
                None if length >= 2
                else "one-edge circle: the unique 1-cell has coincident endpoints"
            ),
        })

    spine_regular = not loop_edges
    boundary_regular = all(x["regular_circle_cw"] for x in boundary_data)
    return {
        "ribbon_invariants": {
            "vertices": model["vertices"],
            "edges": model["edges"],
            "boundary_components": model["boundary_components"],
            "euler_characteristic": model["euler_characteristic"],
            "genus": model["genus"],
        },
        "edge_cells": edge_data,
        "loop_edge_indices": loop_edges,
        "graph_spine_regular_1_cw": spine_regular,
        "boundary_components_audit": boundary_data,
        "all_boundary_circle_cw_regular": boundary_regular,
        "regularity_obstructions": {
            "spine": (
                [f"edge index {i} is a loop; its closed 1-cell is not an interval"
                 for i in loop_edges]
            ),
            "boundary": [
                f"boundary component {x['component_index']} has length 1"
                for x in boundary_data if not x["regular_circle_cw"]
            ],
        },
        "2_cell_status": "not supplied by a ribbon rotation system; no 2-cell regularity claim is made",
        "pl_status": (
            "not certified by this audit alone; a regular cellulation of the "
            "surface requires explicit 2-cells/attaching maps or a separate "
            "surface triangulation"
        ),
        "scope": (
            "exact regularity audit of the graph spine as a 1-dimensional CW "
            "complex and of boundary-circle CW structures; not a full surface "
            "CW or PL certification"
        ),
    }


def disk_fixture():
    return [("a",), ("b",)], [("a", "b")]


def annulus_fixture():
    return [("a", "b")], [("a", "b")]


def verify():
    disk = audit_ribbon_regularity(*disk_fixture())
    annulus = audit_ribbon_regularity(*annulus_fixture())
    assert disk["graph_spine_regular_1_cw"]
    assert disk["all_boundary_circle_cw_regular"]
    assert not annulus["graph_spine_regular_1_cw"]
    assert not annulus["all_boundary_circle_cw_regular"]
    assert annulus["loop_edge_indices"] == [0]
    assert [x["length"] for x in annulus["boundary_components_audit"]] == [1, 1]
    return {
        "disk": {
            "spine_regular": disk["graph_spine_regular_1_cw"],
            "boundary_regular": disk["all_boundary_circle_cw_regular"],
        },
        "annulus": {
            "spine_regular": annulus["graph_spine_regular_1_cw"],
            "boundary_regular": annulus["all_boundary_circle_cw_regular"],
            "loop_edges": annulus["loop_edge_indices"],
            "boundary_lengths": [
                x["length"] for x in annulus["boundary_components_audit"]
            ],
        },
        "2_cells": "not inferred",
        "pl_certification": "not claimed",
    }


if __name__ == "__main__":
    print(verify())
