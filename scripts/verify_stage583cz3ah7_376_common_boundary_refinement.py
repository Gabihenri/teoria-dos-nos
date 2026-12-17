#!/usr/bin/env python3
"""AH.7.376: common boundary subdivision before ribbon/CW gluing.

Each paired boundary circle is refined to the least common multiple of its
edge counts. Boundary edges are split into oriented paths; all face attaching
words are rewritten, preserving the represented CW space and Euler
characteristic. The refined complexes are then passed to AH.7.374.
"""
import copy
import importlib.util
import math
from pathlib import Path


def _load_sibling(filename, module_name):
    path = Path(__file__).resolve().parent / filename
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH374 = _load_sibling(
    "verify_stage583cz3ah7_374_boundary_cw_gluing.py", "ah7374_refine"
)
AH375 = _load_sibling(
    "verify_stage583cz3ah7_375_ribbon_to_cw_gluing.py", "ah7375_refine"
)


def subdivide_boundary_component(complex_data, component_index, target_edges):
    """Refine one boundary circle to target_edges, rewriting all incidences."""
    result = copy.deepcopy(complex_data)
    components = result["boundary_components"]
    if not 0 <= component_index < len(components):
        raise ValueError("boundary component index out of range")
    component = components[component_index]
    old_vertices = list(component["vertices"])
    old_edges = list(component["edges"])
    n = len(old_edges)
    if target_edges < n or target_edges % n:
        raise ValueError("target subdivision must be a positive multiple of current edges")
    factor = target_edges // n
    if factor == 1:
        return result

    new_boundary_vertices = []
    new_boundary_edges = []
    replacement = {}
    for i, edge in enumerate(old_edges):
        start = old_vertices[i]
        end = old_vertices[(i + 1) % n]
        if result["edges"][edge] != (start, end):
            raise ValueError("boundary edge orientation/endpoints disagree before refinement")
        path_vertices = [start]
        for j in range(1, factor):
            vertex = ("AH376_vertex", component_index, i, j, edge)
            if vertex in result["vertices"]:
                raise ValueError("generated subdivision vertex identifier collision")
            result["vertices"].append(vertex)
            path_vertices.append(vertex)
        path_vertices.append(end)

        path_edges = []
        for j in range(factor):
            new_edge = ("AH376_edge", component_index, i, j, edge)
            if new_edge in result["edges"]:
                raise ValueError("generated subdivision edge identifier collision")
            result["edges"][new_edge] = (path_vertices[j], path_vertices[j + 1])
            path_edges.append(new_edge)
        replacement[edge] = path_edges
        new_boundary_vertices.extend(path_vertices[:-1])
        new_boundary_edges.extend(path_edges)

    rewritten_faces = []
    for face in result["faces"]:
        rewritten = []
        for edge, sign in face:
            if edge not in replacement:
                rewritten.append((edge, sign))
            elif sign == 1:
                rewritten.extend((part, 1) for part in replacement[edge])
            else:
                rewritten.extend((part, -1) for part in reversed(replacement[edge]))
        rewritten_faces.append(rewritten)
    result["faces"] = rewritten_faces

    for edge in old_edges:
        del result["edges"][edge]
    component["vertices"] = new_boundary_vertices
    component["edges"] = new_boundary_edges

    # Verify the subdivision is a cellular homeomorphism: delta V = delta E.
    before_chi = len(complex_data["vertices"]) - len(complex_data["edges"]) + len(complex_data["faces"])
    after_chi = len(result["vertices"]) - len(result["edges"]) + len(result["faces"])
    if before_chi != after_chi:
        raise AssertionError("boundary subdivision changed Euler characteristic")
    return result


def refine_paired_boundaries(left, right, boundary_pairs):
    """Refine every paired boundary pair to its least common edge count."""
    left_refined, right_refined = copy.deepcopy(left), copy.deepcopy(right)
    used_left, used_right = set(), set()
    targets = []
    for li, ri in boundary_pairs:
        if li in used_left or ri in used_right:
            raise ValueError("a boundary component cannot be paired more than once")
        used_left.add(li)
        used_right.add(ri)
        if not (0 <= li < len(left_refined["boundary_components"])):
            raise ValueError("left boundary component index out of range")
        if not (0 <= ri < len(right_refined["boundary_components"])):
            raise ValueError("right boundary component index out of range")
        nl = len(left_refined["boundary_components"][li]["edges"])
        nr = len(right_refined["boundary_components"][ri]["edges"])
        target = math.lcm(nl, nr)
        left_refined = subdivide_boundary_component(left_refined, li, target)
        right_refined = subdivide_boundary_component(right_refined, ri, target)
        targets.append({"left_component": li, "right_component": ri,
                        "left_before": nl, "right_before": nr,
                        "common_subdivision": target})
    return left_refined, right_refined, targets


def compose_cw_with_common_refinement(left, right, boundary_pairs, offsets=None):
    left_refined, right_refined, targets = refine_paired_boundaries(
        left, right, boundary_pairs
    )
    quotient = AH374.glue_along_boundary_circles(
        left_refined, right_refined, boundary_pairs, offsets
    )
    chi_left = len(left["vertices"]) - len(left["edges"]) + len(left["faces"])
    chi_right = len(right["vertices"]) - len(right["edges"]) + len(right["faces"])
    if quotient["input_euler"]["left"] != chi_left or quotient["input_euler"]["right"] != chi_right:
        raise AssertionError("refinement changed an input Euler characteristic")
    return {
        "refined_left": left_refined,
        "refined_right": right_refined,
        "refinement": targets,
        "quotient": quotient,
        "euler_before_refinement": {"left": chi_left, "right": chi_right},
        "euler_after_gluing": quotient["quotient_counts"]["euler_characteristic"],
    }


def compose_ribbon_with_common_refinement(left_ribbon, right_ribbon,
                                          boundary_pairs, offsets=None):
    left = AH375.ribbon_to_cw_complex(*left_ribbon)["complex"]
    right = AH375.ribbon_to_cw_complex(*right_ribbon)["complex"]
    return compose_cw_with_common_refinement(left, right, boundary_pairs, offsets)


def _polygon(prefix, n):
    vertices = [f"{prefix}v{i}" for i in range(n)]
    edges = [f"{prefix}e{i}" for i in range(n)]
    return {
        "vertices": vertices,
        "edges": {edges[i]: (vertices[i], vertices[(i + 1) % n]) for i in range(n)},
        "faces": [[(edge, 1) for edge in edges]],
        "boundary_components": [{"vertices": vertices, "edges": edges}],
    }


def verify():
    triangle, square = _polygon("t", 3), _polygon("s", 4)
    result = compose_cw_with_common_refinement(triangle, square, [(0, 0)])
    assert result["refinement"][0]["common_subdivision"] == 12
    assert len(result["refined_left"]["boundary_components"][0]["edges"]) == 12
    assert len(result["refined_right"]["boundary_components"][0]["edges"]) == 12
    assert result["quotient"]["quotient_counts"] == {
        "vertices": 12, "edges": 12, "faces": 2, "euler_characteristic": 2
    }
    return {
        "common_subdivision": result["refinement"],
        "quotient": result["quotient"]["quotient_counts"],
        "euler_before_refinement": result["euler_before_refinement"],
        "scope": "finite CW boundary cycles; LCM subdivision; paired circles only",
    }


if __name__ == "__main__":
    print(verify())
