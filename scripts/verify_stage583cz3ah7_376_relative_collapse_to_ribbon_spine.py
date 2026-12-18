#!/usr/bin/env python3
"""AH.7.376: certify elementary simplicial collapses to a ribbon spine."""
import importlib.util
from pathlib import Path
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7375", ROOT / "verify_stage583cz3ah7_375_regular_ribbon_thickening.py"
)
THICKENING = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(THICKENING)


def _edge(a, b):
    if a == b:
        raise ValueError("degenerate edge")
    return tuple(sorted((a, b), key=repr))


def build_spine_subcomplex(vertex_cycles, edge_pairs, complex_data):
    """Choose center-to-dart-to-band-center paths as a subdivision of G."""
    ribbon = THICKENING.AH.analyze_ribbon_patch(vertex_cycles, edge_pairs)
    sigma_cycles = ribbon["vertex_cycles"]
    dart_vertex = {
        dart: vi for vi, cycle in enumerate(sigma_cycles) for dart in cycle
    }
    dart_ends = {}
    for vi, cycle in enumerate(sigma_cycles):
        for dart in cycle:
            dart_ends[dart] = (
                ("corner", vi, dart, "L"),
                ("corner", vi, dart, "R"),
            )

    vertices = set()
    edges = set()
    for vi in range(len(sigma_cycles)):
        vertices.add(("center", vi))
    alpha = ribbon["alpha"]
    for dart, opposite in alpha.items():
        if repr(dart) > repr(opposite):
            continue
        band_center = ("band_center", dart, opposite)
        vertices.add(band_center)
        left_d, _ = dart_ends[dart]
        left_o, _ = dart_ends[opposite]
        center_d = ("center", dart_vertex[dart])
        center_o = ("center", dart_vertex[opposite])
        vertices.update((left_d, left_o))
        edges.update((_edge(center_d, left_d), _edge(left_d, band_center),
                      _edge(band_center, left_o), _edge(left_o, center_o)))
    if not vertices <= set(complex_data["vertices"]):
        raise AssertionError("spine uses a vertex absent from the triangulation")
    if not edges <= set(complex_data["edges"]):
        raise AssertionError("spine uses an edge absent from the triangulation")
    return vertices, edges


def certify_relative_collapse(vertex_cycles, edge_pairs):
    complex_data = THICKENING.triangulate_ribbon_patch(vertex_cycles, edge_pairs)
    target_vertices, target_edges = build_spine_subcomplex(
        vertex_cycles, edge_pairs, complex_data
    )
    vertices = set(complex_data["vertices"])
    edges = set(complex_data["edges"])
    triangles = set(complex_data["triangles"])
    collapse_2d = []
    collapse_1d = []

    # Relative elementary 2-collapses: never delete a target-spine edge.
    while triangles:
        incidence = Counter()
        for tri in triangles:
            a, b, c = tri
            for edge in (_edge(a, b), _edge(b, c), _edge(c, a)):
                incidence[edge] += 1
        choices = []
        for tri in triangles:
            a, b, c = tri
            for edge in (_edge(a, b), _edge(b, c), _edge(c, a)):
                if incidence[edge] == 1 and edge not in target_edges:
                    choices.append((repr(tri), repr(edge), tri, edge))
        if not choices:
            raise ValueError("no free non-spine edge: relative 2-collapse is stuck")
        _, _, tri, free_edge = min(choices)
        triangles.remove(tri)
        edges.remove(free_edge)
        collapse_2d.append({"triangle": tri, "free_edge": free_edge})

    # Collapse remaining non-spine forest edges by deleting a free non-spine
    # endpoint. Target vertices and target edges are never removed.
    while edges != target_edges:
        degree = Counter(v for edge in edges for v in edge)
        choices = []
        for edge in edges - target_edges:
            for vertex in edge:
                if vertex not in target_vertices and degree[vertex] == 1:
                    choices.append((repr(edge), repr(vertex), edge, vertex))
        if not choices:
            raise ValueError("residual 1-complex is not collapsible onto the spine")
        _, _, edge, vertex = min(choices)
        edges.remove(edge)
        vertices.remove(vertex)
        collapse_1d.append({"edge": edge, "free_vertex": vertex})

    if vertices != target_vertices:
        raise ValueError("collapse left vertices outside the declared spine")
    if triangles:
        raise AssertionError("2-simplices remain after collapse")
    if not target_edges <= edges:
        raise AssertionError("collapse deleted part of the spine")

    # Replay the certificate independently from the original complex.
    replay_vertices = set(complex_data["vertices"])
    replay_edges = set(complex_data["edges"])
    replay_triangles = set(complex_data["triangles"])
    for step in collapse_2d:
        tri, free_edge = step["triangle"], step["free_edge"]
        incidences = Counter()
        for face in replay_triangles:
            a, b, c = face
            for edge in (_edge(a, b), _edge(b, c), _edge(c, a)):
                incidences[edge] += 1
        if tri not in replay_triangles or incidences[free_edge] != 1:
            raise AssertionError("invalid 2-collapse certificate")
        if free_edge in target_edges:
            raise AssertionError("certificate removes a spine edge")
        replay_triangles.remove(tri)
        replay_edges.remove(free_edge)
    for step in collapse_1d:
        edge, vertex = step["edge"], step["free_vertex"]
        degree = Counter(v for e in replay_edges for v in e)
        if edge not in replay_edges or degree[vertex] != 1:
            raise AssertionError("invalid 1-collapse certificate")
        if vertex in target_vertices or edge in target_edges:
            raise AssertionError("certificate removes a spine cell")
        replay_edges.remove(edge)
        replay_vertices.remove(vertex)
    if replay_vertices != target_vertices or replay_edges != target_edges or replay_triangles:
        raise AssertionError("replayed collapse does not terminate at the spine")

    graph_cycle_rank = len(target_edges) - len(target_vertices) + 1
    ribbon_cycle_rank = len(edge_pairs) - len(sigma_cycles_from(vertex_cycles)) + 1
    if graph_cycle_rank != ribbon_cycle_rank:
        raise AssertionError("spine is not a subdivision of the underlying graph")

    return {
        "input": complex_data["counts"],
        "spine": {
            "vertices": len(target_vertices),
            "edges": len(target_edges),
            "cycle_rank": graph_cycle_rank,
        },
        "collapses": {
            "triangle_edge_pairs": len(collapse_2d),
            "edge_vertex_pairs": len(collapse_1d),
            "sequence_2d": collapse_2d,
            "sequence_1d": collapse_1d,
        },
        "certificate_replayed": True,
        "relative_elementary_collapse": True,
        "scope": (
            "the supplied triangulated disc-and-band model collapses by "
            "elementary simplicial pairs onto the selected subdivided spine; "
            "no general theorem for arbitrary ribbon CW presentations is claimed"
        ),
    }


def sigma_cycles_from(vertex_cycles):
    return [tuple(cycle) for cycle in vertex_cycles]


def disk_fixture():
    return [("a",), ("b",)], [("a", "b")]


def annulus_fixture():
    return [("a", "b")], [("a", "b")]


def bouquet_fixture():
    # One vertex with two loop edges.
    return [("a", "b", "c", "d")], [("a", "b"), ("c", "d")]


def theta_fixture():
    # Two vertices joined by three parallel edges.
    return [("a", "b", "c"), ("d", "e", "f")], [
        ("a", "d"), ("b", "e"), ("c", "f")
    ]


def verify():
    fixtures = {
        "disk": (disk_fixture(), 0),
        "annulus": (annulus_fixture(), 1),
        "bouquet_two_loops": (bouquet_fixture(), 2),
        "theta_graph": (theta_fixture(), 2),
    }
    results = {}
    for name, (fixture, expected_rank) in fixtures.items():
        result = certify_relative_collapse(*fixture)
        assert result["certificate_replayed"]
        assert result["spine"]["cycle_rank"] == expected_rank
        results[name] = result
    return results


if __name__ == "__main__":
    print(verify())
