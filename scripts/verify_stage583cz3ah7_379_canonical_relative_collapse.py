#!/usr/bin/env python3
"""AH.7.379: canonical relative collapse schedule for the disc-band model.

The schedule is local and deterministic: peel each band along its four
unattached boundary edges, remove its two attachment triangles, then peel
the vertex-disc sectors and finally collapse the residual leaf edges.
"""
import importlib.util
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7376", ROOT / "verify_stage583cz3ah7_376_relative_collapse_to_ribbon_spine.py"
)
COLLAPSE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(COLLAPSE)
THICKENING = COLLAPSE.THICKENING


def edge(a, b):
    if a == b:
        raise ValueError("degenerate edge")
    return tuple(sorted((a, b), key=repr))


def triangle(a, b, c):
    if len({a, b, c}) != 3:
        raise ValueError("degenerate triangle")
    return tuple(sorted((a, b, c), key=repr))


def incidence_of_triangles(triangles):
    incidence = Counter()
    for tri in triangles:
        a, b, c = tri
        for e in (edge(a, b), edge(b, c), edge(c, a)):
            incidence[e] += 1
    return incidence


def degree_of_edges(edges):
    return Counter(v for e in edges for v in e)


def canonical_relative_collapse(vertex_cycles, edge_pairs):
    """Produce and replay an explicit collapse onto the AH.7.376 spine."""
    complex_data = THICKENING.triangulate_ribbon_patch(vertex_cycles, edge_pairs)
    target_vertices, target_edges = COLLAPSE.build_spine_subcomplex(
        vertex_cycles, edge_pairs, complex_data
    )
    vertices = set(complex_data["vertices"])
    edges = set(complex_data["edges"])
    triangles = set(complex_data["triangles"])
    initial_counts = dict(complex_data["counts"])
    steps_2d = []
    steps_1d = []

    ribbon = THICKENING.AH.analyze_ribbon_patch(vertex_cycles, edge_pairs)
    alpha = ribbon["alpha"]
    # Phase I: each six-triangle band fan. Four free outer edges peel first;
    # the two remaining attachment triangles peel along center--R edges.
    band_midpoints = []
    for dart, opposite in alpha.items():
        if repr(dart) > repr(opposite):
            continue
        dl, dr = (("corner", next(i for i,c in enumerate(ribbon["vertex_cycles"]) if dart in c), dart, "L"),
                  ("corner", next(i for i,c in enumerate(ribbon["vertex_cycles"]) if dart in c), dart, "R"))
        oi = next(i for i,c in enumerate(ribbon["vertex_cycles"]) if opposite in c)
        ol, or_ = (("corner", oi, opposite, "L"), ("corner", oi, opposite, "R"))
        center = ("band_center", dart, opposite)
        m1 = ("band_side_mid", dart, opposite, 0)
        m2 = ("band_side_mid", dart, opposite, 1)
        band_midpoints.extend((m1, m2))
        outer = [
            (edge(dr, m1), triangle(center, dr, m1)),
            (edge(m1, ol), triangle(center, m1, ol)),
            (edge(or_, m2), triangle(center, or_, m2)),
            (edge(m2, dl), triangle(center, m2, dl)),
        ]
        for free_edge, tri in outer:
            _remove_triangle(triangles, edges, tri, free_edge, target_edges, steps_2d)
        for right_corner, left_corner in ((dr, dl), (or_, ol)):
            free_edge = edge(center, right_corner)
            tri = triangle(center, left_corner, right_corner)
            _remove_triangle(triangles, edges, tri, free_edge, target_edges, steps_2d)

    # Phase II: each vertex-disc fan. The two sector-boundary edges per dart
    # are free after all bands have been peeled; the attachment triangle then
    # peels along center--R, leaving only the chosen center--L spine edge.
    sector_midpoints = []
    right_corners = []
    for vi, cycle in enumerate(ribbon["vertex_cycles"]):
        center = ("center", vi)
        for j, dart in enumerate(cycle):
            next_dart = cycle[(j + 1) % len(cycle)]
            left = ("corner", vi, dart, "L")
            right = ("corner", vi, dart, "R")
            mid = ("sector_mid", vi, dart)
            next_left = ("corner", vi, next_dart, "L")
            sector_midpoints.append(mid)
            right_corners.append(right)
            _remove_triangle(
                triangles, edges, triangle(center, right, mid), edge(right, mid),
                target_edges, steps_2d
            )
            _remove_triangle(
                triangles, edges, triangle(center, mid, next_left), edge(mid, next_left),
                target_edges, steps_2d
            )
            _remove_triangle(
                triangles, edges, triangle(center, left, right), edge(center, right),
                target_edges, steps_2d
            )

    if triangles:
        raise AssertionError(f"canonical 2-collapse left {len(triangles)} triangles")
    if edges - target_edges != {
        edge(("band_center", d, a), m)
        for d, a in alpha.items() if repr(d) < repr(a)
        for m in (("band_side_mid", d, a, 0), ("band_side_mid", d, a, 1))
    } | {
        edge(("center", vi), ("sector_mid", vi, d))
        for vi, cyc in enumerate(ribbon["vertex_cycles"]) for d in cyc
    } | {
        edge(("corner", vi, d, "L"), ("corner", vi, d, "R"))
        for vi, cyc in enumerate(ribbon["vertex_cycles"]) for d in cyc
    }:
        raise AssertionError("residual 1-skeleton differs from the predicted leaf-edge forest")

    # Phase III: all residual non-spine edges have a unique non-spine leaf.
    for vi, cycle in enumerate(ribbon["vertex_cycles"]):
        center = ("center", vi)
        for dart in cycle:
            mid = ("sector_mid", vi, dart)
            _remove_leaf_edge(edges, vertices, edge(center, mid), mid, target_edges,
                              target_vertices, steps_1d)
    for dart, opposite in alpha.items():
        if repr(dart) < repr(opposite):
            center = ("band_center", dart, opposite)
            for side in (0, 1):
                mid = ("band_side_mid", dart, opposite, side)
                _remove_leaf_edge(edges, vertices, edge(center, mid), mid, target_edges,
                                  target_vertices, steps_1d)
    for vi, cycle in enumerate(ribbon["vertex_cycles"]):
        for dart in cycle:
            left = ("corner", vi, dart, "L")
            right = ("corner", vi, dart, "R")
            _remove_leaf_edge(edges, vertices, edge(left, right), right, target_edges,
                              target_vertices, steps_1d)

    if vertices != target_vertices or edges != target_edges or triangles:
        raise AssertionError("canonical schedule did not terminate exactly at the spine")

    # Independent replay from the original abstract simplicial complex.
    replay_v = set(complex_data["vertices"])
    replay_e = set(complex_data["edges"])
    replay_t = set(complex_data["triangles"])
    for step in steps_2d:
        incidence = incidence_of_triangles(replay_t)
        if step["triangle"] not in replay_t or incidence[step["free_edge"]] != 1:
            raise AssertionError("invalid replayed elementary 2-collapse")
        if step["free_edge"] in target_edges:
            raise AssertionError("2-collapse deletes a target-spine edge")
        replay_t.remove(step["triangle"])
        replay_e.remove(step["free_edge"])
    for step in steps_1d:
        degree = degree_of_edges(replay_e)
        if step["edge"] not in replay_e or degree[step["free_vertex"]] != 1:
            raise AssertionError("invalid replayed elementary 1-collapse")
        if step["edge"] in target_edges or step["free_vertex"] in target_vertices:
            raise AssertionError("1-collapse deletes a target-spine cell")
        replay_e.remove(step["edge"])
        replay_v.remove(step["free_vertex"])
    if replay_v != target_vertices or replay_e != target_edges or replay_t:
        raise AssertionError("independent replay does not end at the spine")

    return {
        "input": initial_counts,
        "spine": {
            "vertices": len(target_vertices),
            "edges": len(target_edges),
            "cycle_rank": len(target_edges) - len(target_vertices) + 1,
        },
        "collapse_counts": {
            "triangle_edge_pairs": len(steps_2d),
            "edge_vertex_pairs": len(steps_1d),
        },
        "certificate_replayed": True,
        "canonical_schedule": True,
        "scope": "all finite connected orientable rotation systems represented by the AH.7.375 disc-and-band triangulation, subject to the model's simplicial gluing assumptions",
    }


def _remove_triangle(triangles, edges, tri, free_edge, target_edges, log):
    incidence = incidence_of_triangles(triangles)
    if tri not in triangles:
        raise AssertionError(f"scheduled triangle absent: {tri}")
    if incidence[free_edge] != 1:
        raise AssertionError(f"scheduled edge is not free: {free_edge}")
    if free_edge in target_edges:
        raise AssertionError("scheduled 2-collapse would remove a spine edge")
    triangles.remove(tri)
    edges.remove(free_edge)
    log.append({"triangle": tri, "free_edge": free_edge})


def _remove_leaf_edge(edges, vertices, e, free_vertex, target_edges, target_vertices, log):
    degree = degree_of_edges(edges)
    if e not in edges or degree[free_vertex] != 1 or free_vertex not in e:
        raise AssertionError(f"scheduled vertex is not a free leaf: {free_vertex}")
    if e in target_edges or free_vertex in target_vertices:
        raise AssertionError("scheduled 1-collapse would remove a spine cell")
    edges.remove(e)
    vertices.remove(free_vertex)
    log.append({"edge": e, "free_vertex": free_vertex})


def fixtures():
    return {
        "disk": ([( "a",), ("b",)], [("a", "b")]),
        "annulus": ([( "a", "b")], [("a", "b")]),
        "bouquet_three_loops": ([( "a","b","c","d","e","f")],
                                [("a","b"),("c","d"),("e","f")]),
        "theta_four_edges": ([( "a","b","c","d"),("e","f","g","h")],
                             [("a","e"),("b","f"),("c","g"),("d","h")]),
        "high_valence_tree": ([( "a","b","c","d","e"),("f",),("g",),("h",),("i",)],
                              [("a","f"),("b","g"),("c","h"),("d","i")]),
        "bridge_with_loop": ([( "a","b","c"),("d",)], [("a","d"),("b","c")]),
        "genus_one_torus_with_one_boundary": ([( "a","b","c","d")],
                                               [("a","c"),("b","d")]),
    }


def verify():
    results = {}
    for name, fixture in fixtures().items():
        result = canonical_relative_collapse(*fixture)
        if not result["certificate_replayed"]:
            raise AssertionError(f"{name}: certificate replay failed")
        results[name] = {
            "genus": result["input"]["genus"],
            "boundary_components": result["input"]["boundary_components"],
            "cycle_rank": result["spine"]["cycle_rank"],
            "collapse_counts": result["collapse_counts"],
        }
    return {
        "fixtures_tested": len(results),
        "results": results,
        "claim": "explicit relative elementary collapse schedule verified for all fixtures; local proof in diary extends by construction to every finite input in this model",
    }


if __name__ == "__main__":
    print(verify())
