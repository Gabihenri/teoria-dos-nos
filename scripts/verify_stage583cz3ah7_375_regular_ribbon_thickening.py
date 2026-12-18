#!/usr/bin/env python3
"""AH.7.375: explicit triangulated thickening of an orientable ribbon graph.

Each vertex disc is triangulated as a fan. Each untwisted band is a rectangle
attached along its two dart intervals and split by a diagonal. The output is
an abstract simplicial complex; no quotient-identification of distinct
vertices inside a simplex is permitted.
"""
import importlib.util
from pathlib import Path
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7367", ROOT / "verify_stage583cz3ah7_367_ribbon_patch_boundaries.py"
)
AH = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH)


def _edge(a, b):
    if a == b:
        raise ValueError("simplicial edge has repeated endpoint")
    return tuple(sorted((a, b), key=repr))


def _triangle(a, b, c):
    if len({a, b, c}) != 3:
        raise ValueError("degenerate triangle in thickening")
    return tuple(sorted((a, b, c), key=repr))


def triangulate_ribbon_patch(vertex_cycles, edge_pairs):
    ribbon = AH.analyze_ribbon_patch(vertex_cycles, edge_pairs)
    sigma_cycles = ribbon["vertex_cycles"]
    alpha = ribbon["alpha"]
    dart_vertex = {
        dart: vi for vi, cycle in enumerate(sigma_cycles) for dart in cycle
    }

    vertices = set()
    edges = set()
    triangles = set()
    dart_ends = {}

    def node(vi, dart, side):
        return ("corner", vi, dart, side)

    # Triangulate every vertex disc as a fan from a distinct center.
    for vi, cycle in enumerate(sigma_cycles):
        center = ("center", vi)
        vertices.add(center)
        for dart in cycle:
            left, right = node(vi, dart, "L"), node(vi, dart, "R")
            dart_ends[dart] = (left, right)
            vertices.update((left, right))
        for i, dart in enumerate(cycle):
            nxt = cycle[(i + 1) % len(cycle)]
            left, right = dart_ends[dart]
            next_left, _ = dart_ends[nxt]
            edges.update((_edge(left, right), _edge(right, next_left),
                          _edge(center, left), _edge(center, right),
                          _edge(center, next_left)))
            triangles.add(_triangle(center, left, right))
            triangles.add(_triangle(center, right, next_left))

    # Each band is a rectangle. Its attaching intervals are the dart
    # edges; its two long sides are new boundary edges. A fresh center
    # vertex and four triangles avoid choosing a diagonal that could
    # coincide with an existing boundary edge in a loop-band case.
    for dart, opposite in alpha.items():
        if repr(dart) > repr(opposite):
            continue
        vi, vj = dart_vertex[dart], dart_vertex[opposite]
        dl, dr = dart_ends[dart]
        ol, or_ = dart_ends[opposite]
        band_center = ("band_center", dart, opposite)
        vertices.add(band_center)
        rectangle_cycle = (dl, dr, or_, ol)
        for i, corner in enumerate(rectangle_cycle):
            nxt = rectangle_cycle[(i + 1) % 4]
            edges.add(_edge(corner, nxt))
            edges.add(_edge(band_center, corner))
            triangles.add(_triangle(band_center, corner, nxt))

    # Recompute exact edge incidence from all triangles.
    incidence = Counter()
    for tri in triangles:
        a, b, c = tri
        incidence[_edge(a, b)] += 1
        incidence[_edge(b, c)] += 1
        incidence[_edge(c, a)] += 1
    if set(incidence) != edges:
        raise AssertionError("edge set differs from triangle boundary closure")
    if any(count not in (1, 2) for count in incidence.values()):
        raise ValueError("not a 2-manifold with boundary: edge incidence not 1 or 2")

    boundary_edges = [edge for edge, count in incidence.items() if count == 1]
    boundary_degree = Counter(v for edge in boundary_edges for v in edge)
    if any(degree != 2 for degree in boundary_degree.values()):
        raise ValueError("boundary is not a disjoint union of polygonal circles")

    adjacency = defaultdict(set)
    for edge in edges:
        a, b = edge
        adjacency[a].add(b)
        adjacency[b].add(a)
    seen = set()
    components = 0
    for v in vertices:
        if v in seen:
            continue
        components += 1
        stack = [v]
        seen.add(v)
        while stack:
            u = stack.pop()
            for w in adjacency[u] - seen:
                seen.add(w)
                stack.append(w)
    if components != 1:
        raise ValueError("triangulated thickening is disconnected")

    chi = len(vertices) - len(edges) + len(triangles)
    if chi != ribbon["euler_characteristic"]:
        raise AssertionError("triangulated thickening has wrong Euler characteristic")

    # Count boundary components from the graph of incidence-one edges.
    badj = defaultdict(set)
    for a, b in boundary_edges:
        badj[a].add(b)
        badj[b].add(a)
    bseen = set()
    bcomponents = 0
    for v in badj:
        if v in bseen:
            continue
        bcomponents += 1
        stack = [v]
        bseen.add(v)
        while stack:
            u = stack.pop()
            for w in badj[u] - bseen:
                bseen.add(w)
                stack.append(w)
    if bcomponents != ribbon["boundary_components"]:
        raise AssertionError("boundary component count differs from ribbon permutation")

    genus_numerator = 2 - bcomponents - chi
    if genus_numerator < 0 or genus_numerator % 2:
        raise AssertionError("triangulated surface Euler data is inconsistent")
    genus = genus_numerator // 2
    if genus != ribbon["genus"]:
        raise AssertionError("triangulated surface genus differs from ribbon genus")

    return {
        "vertices": sorted(vertices, key=repr),
        "edges": sorted(edges, key=repr),
        "triangles": sorted(triangles, key=repr),
        "boundary_edges": sorted(boundary_edges, key=repr),
        "counts": {
            "V": len(vertices), "E": len(edges), "F": len(triangles),
            "chi": chi, "boundary_components": bcomponents, "genus": genus,
        },
        "edge_incidence": dict(incidence),
        "regular_simplicial_complex": True,
        "ribbon_invariants": {
            "chi": ribbon["euler_characteristic"],
            "boundary_components": ribbon["boundary_components"],
            "genus": ribbon["genus"],
        },
        "scope": (
            "explicit abstract triangulation of vertex discs and untwisted "
            "edge bands for the orientable ribbon thickening; the collapse "
            "map to the ribbon spine is topological intent, not separately "
            "encoded as a simplicial map"
        ),
    }


def disk_fixture():
    return [("a",), ("b",)], [("a", "b")]


def annulus_fixture():
    return [("a", "b")], [("a", "b")]


def verify():
    disk = triangulate_ribbon_patch(*disk_fixture())
    annulus = triangulate_ribbon_patch(*annulus_fixture())
    assert disk["counts"]["chi"] == 1
    assert disk["counts"]["boundary_components"] == 1
    assert disk["counts"]["genus"] == 0
    assert annulus["counts"]["chi"] == 0
    assert annulus["counts"]["boundary_components"] == 2
    assert annulus["counts"]["genus"] == 0
    assert all(x in (1, 2) for x in disk["edge_incidence"].values())
    assert all(x in (1, 2) for x in annulus["edge_incidence"].values())
    return {
        "disk": disk["counts"],
        "annulus": annulus["counts"],
        "all_edge_incidences_valid": True,
        "regular_simplicial_complex": True,
    }


if __name__ == "__main__":
    print(verify())
