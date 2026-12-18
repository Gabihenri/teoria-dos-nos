#!/usr/bin/env python3
"""AH.7.373: explicit edge-path maps into a common boundary refinement.

The certificates describe combinatorial subdivision maps. They do not by
themselves prove that arbitrary attaching maps define regular PL cells.
"""
from math import lcm
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_stage583cz3ah7_371_common_boundary_subdivision as subdivision
from verify_stage583cz3ah7_370_oriented_cellular_sewing import validate_surface


def _oriented_endpoints(surface, dart):
    eid, sign = dart
    u, v = surface["edges"][eid]
    return (u, v) if sign == 1 else (v, u)


def _walk_vertices(surface, walk):
    if not walk:
        raise ValueError("cell boundary walk cannot be empty")
    vertices = []
    first_start = None
    previous_end = None
    for dart in walk:
        start, end = _oriented_endpoints(surface, dart)
        if previous_end is not None and previous_end != start:
            raise ValueError("cell boundary walk is not endpoint-contiguous")
        if first_start is None:
            first_start = start
        vertices.append(start)
        previous_end = end
    if previous_end != first_start:
        raise ValueError("cell boundary walk is not closed")
    return vertices


def _expand_dart(dart, edge_map):
    eid, sign = dart
    chain = edge_map[eid]
    if sign == 1:
        return [(piece, 1) for piece in chain]
    return [(piece, -1) for piece in reversed(chain)]


def _map_walk(walk, edge_map):
    return [mapped for dart in walk for mapped in _expand_dart(dart, edge_map)]


def certify_refinement_map(base, selected_cycle, target_length):
    """Certify the identity subdivision map base -> refined cellulation."""
    validate_surface(base)
    refined, refined_cycle = subdivision.subdivide_selected_boundary(
        base, selected_cycle, target_length
    )
    factor = target_length // len(selected_cycle)
    edge_map = {}
    vertex_map = {v: v for v in base["vertices"]}
    vertex_positions = {}

    for eid, (u, v) in base["edges"].items():
        if any(boundary_eid == eid for boundary_eid, _ in selected_cycle):
            chain = [f"{eid}__subedge_{i}" for i in range(factor)]
            edge_map[eid] = chain
            for i in range(1, factor):
                vertex_positions[f"{eid}__subvertex_{i}"] = {
                    "edge": eid, "parameter": [i, factor]
                }
        else:
            edge_map[eid] = [eid]

    for eid, chain in edge_map.items():
        old_u, old_v = base["edges"][eid]
        first_u = refined["edges"][chain[0]][0]
        last_v = refined["edges"][chain[-1]][1]
        if (first_u, last_v) != (old_u, old_v):
            raise AssertionError(f"edge path for {eid} has wrong endpoints")
        for left, right in zip(chain, chain[1:]):
            if refined["edges"][left][1] != refined["edges"][right][0]:
                raise AssertionError(f"edge path for {eid} is discontinuous")

    face_map = []
    for index, face in enumerate(base["faces"]):
        mapped = _map_walk(face, edge_map)
        if mapped != refined["faces"][index]:
            raise AssertionError(f"face {index} is not respected by the edge map")
        _walk_vertices(base, face)
        _walk_vertices(refined, mapped)
        face_map.append(mapped)

    boundary_map = []
    for index, cycle in enumerate(base["boundary_cycles"]):
        mapped = _map_walk(cycle, edge_map)
        if mapped != refined["boundary_cycles"][index]:
            raise AssertionError(f"boundary component {index} is not respected")
        _walk_vertices(base, cycle)
        _walk_vertices(refined, mapped)
        boundary_map.append(mapped)

    delta_v = len(refined["vertices"]) - len(base["vertices"])
    delta_e = len(refined["edges"]) - len(base["edges"])
    if delta_v != delta_e:
        raise AssertionError("subdivision must add equal numbers of vertices and edges")
    return {
        "source": base,
        "target": refined,
        "edge_map": edge_map,
        "vertex_map": vertex_map,
        "new_vertex_positions": vertex_positions,
        "face_map": face_map,
        "boundary_map": boundary_map,
        "delta_vertices": delta_v,
        "delta_edges": delta_e,
        "delta_euler": delta_v - delta_e,
        "selected_boundary_length": len(refined_cycle),
    }


def certify_common_refinement_maps(base, selected_cycle, length_a, length_b):
    """Map both refinements into one canonical common refinement."""
    if (not isinstance(length_a, int) or not isinstance(length_b, int)
            or length_a < len(selected_cycle) or length_b < len(selected_cycle)
            or length_a % len(selected_cycle) or length_b % len(selected_cycle)):
        raise ValueError("both lengths must be multiples of the selected boundary length")
    common_length = lcm(length_a, length_b)
    common = certify_refinement_map(base, selected_cycle, common_length)["target"]

    def map_to_common(source_length):
        source = certify_refinement_map(base, selected_cycle, source_length)["target"]
        q = common_length // source_length
        edge_map = {}
        vertex_map = {v: v for v in base["vertices"]}
        for eid in base["edges"]:
            if any(boundary_eid == eid for boundary_eid, _ in selected_cycle):
                source_factor = source_length // len(selected_cycle)
                target_factor = common_length // len(selected_cycle)
                chain = []
                for i in range(source_factor):
                    chain.append(f"{eid}__subedge_{i}")
                # Each source subedge is refined into q target subedges.
                for i in range(1, source_factor):
                    vertex_map[f"{eid}__subvertex_{i}"] = (
                        f"{eid}__subvertex_{i * q}"
                    )
                for i in range(source_factor):
                    src_eid = f"{eid}__subedge_{i}"
                    edge_map[src_eid] = [
                        f"{eid}__subedge_{j}" for j in range(i * q, (i + 1) * q)
                    ]
                if target_factor != source_factor * q:
                    raise AssertionError("inconsistent common refinement factor")
            else:
                edge_map[eid] = [eid]

        for eid in source["edges"]:
            if eid not in edge_map:
                edge_map[eid] = [eid]

        mapped_faces = [_map_walk(face, edge_map) for face in source["faces"]]
        mapped_boundaries = [
            _map_walk(cycle, edge_map) for cycle in source["boundary_cycles"]
        ]
        if mapped_faces != common["faces"]:
            raise AssertionError("face maps do not agree in the common refinement")
        if mapped_boundaries != common["boundary_cycles"]:
            raise AssertionError("boundary maps do not agree in the common refinement")
        for face in mapped_faces:
            _walk_vertices(common, face)
        return {
            "source_length": source_length,
            "target_length": common_length,
            "edge_map": edge_map,
            "vertex_map": vertex_map,
            "faces_agree": True,
            "boundaries_agree": True,
        }

    return {
        "common_length": common_length,
        "common_refinement": common,
        "map_a": map_to_common(length_a),
        "map_b": map_to_common(length_b),
    }


def square_disk(prefix):
    vertices = [f"{prefix}v{i}" for i in range(4)]
    edges = {f"{prefix}e{i}": (vertices[i], vertices[(i + 1) % 4]) for i in range(4)}
    cycle = [(f"{prefix}e{i}", 1) for i in range(4)]
    return {"vertices": vertices, "edges": edges, "faces": [cycle], "boundary_cycles": [cycle]}


def verify():
    base = square_disk("sq")
    cycle = base["boundary_cycles"][0]
    first = certify_refinement_map(base, cycle, 12)
    second = certify_refinement_map(base, cycle, 24)
    common = certify_common_refinement_maps(base, cycle, 12, 24)
    assert first["delta_euler"] == second["delta_euler"] == 0
    assert common["common_length"] == 24
    assert common["map_a"]["faces_agree"] and common["map_b"]["faces_agree"]
    assert common["map_a"]["boundaries_agree"] and common["map_b"]["boundaries_agree"]
    return {
        "refinement_lengths": [12, 24],
        "common_refinement_length": common["common_length"],
        "both_maps_respect_faces_and_boundaries": True,
        "scope": "explicit edge-path subdivision morphisms; not a general PL realization theorem",
    }


if __name__ == "__main__":
    print(verify())
