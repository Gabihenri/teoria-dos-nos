"""Check disk-planarity of an oriented tangle rotation system.

The input rotation at each crossing and the cyclic order of boundary ports are
assumed to have been transcribed independently from a diagram. This checker
tests realizability of that combinatorial map; it does not infer the rotations
from an image or certify Reidemeister equivalence.
"""
from __future__ import annotations

from collections import defaultdict

from scripts.verify_oriented_tangle_transcription import (
    OrientedTangle,
    validate_tangle,
)

Dart = tuple[str, int]
Vertex = tuple[str, str]


def validate_disk_planarity(tangle: OrientedTangle) -> list[str]:
    """Return errors if the supplied rotation system is not realizable in a disk.

    Construction: adjoin a boundary 4-cycle in the prescribed port order.
    At each port, choose the rotation (incoming boundary dart, outgoing
    boundary dart, tangle dart), so the boundary cycle is a distinguished face.
    For each connected component of the resulting orientable ribbon graph,
    compute g=(2-V+E-F)/2 from the dart permutations. The chosen port
    rotations force the prescribed boundary cycle to be a face: this is a
    construction invariant, not an additional independent planarity test.
    """
    base_errors = validate_tangle(tangle)
    if base_errors:
        return ["tangle must pass validate_tangle before planarity: " + "; ".join(base_errors)]

    crossing_for_halfedge: dict[str, str] = {}
    for crossing in tangle.crossings:
        for halfedge in crossing.cyclic_order:
            crossing_for_halfedge[halfedge] = crossing.crossing_id

    # Each arc contributes two darts, paired by alpha.
    alpha: dict[Dart, Dart] = {}
    dart_at_halfedge: dict[str, Dart] = {}
    dart_at_port: dict[str, Dart] = {}
    vertex_of_dart: dict[Dart, Vertex] = {}
    edge_pairs: list[tuple[Dart, Dart]] = []

    for arc in tangle.arcs:
        d_source: Dart = (f"arc:{arc.arc_id}", 0)
        d_target: Dart = (f"arc:{arc.arc_id}", 1)
        alpha[d_source] = d_target
        alpha[d_target] = d_source
        edge_pairs.append((d_source, d_target))
        for endpoint, dart in ((arc.source, d_source), (arc.target, d_target)):
            kind, identifier = endpoint
            if kind == "crossing":
                crossing_id = crossing_for_halfedge[identifier]
                vertex_of_dart[dart] = ("crossing", crossing_id)
                dart_at_halfedge[identifier] = dart
            else:
                vertex_of_dart[dart] = ("port", identifier)
                dart_at_port[identifier] = dart

    # Add the oriented boundary cycle p_i -> p_(i+1).
    boundary_out: dict[str, Dart] = {}
    boundary_in: dict[str, Dart] = {}
    for i, port in enumerate(tangle.boundary_order):
        next_port = tangle.boundary_order[(i + 1) % 4]
        d_out: Dart = (f"boundary:{i}", 0)
        d_in: Dart = (f"boundary:{i}", 1)
        alpha[d_out] = d_in
        alpha[d_in] = d_out
        edge_pairs.append((d_out, d_in))
        boundary_out[port] = d_out
        boundary_in[next_port] = d_in
        vertex_of_dart[d_out] = ("port", port)
        vertex_of_dart[d_in] = ("port", next_port)

    # sigma is the cyclic rotation at each vertex.
    rotations: dict[Vertex, list[Dart]] = {}
    for crossing in tangle.crossings:
        rotations[("crossing", crossing.crossing_id)] = [
            dart_at_halfedge[h] for h in crossing.cyclic_order
        ]
    for port in tangle.boundary_order:
        rotations[("port", port)] = [
            boundary_in[port],
            boundary_out[port],
            dart_at_port[port],
        ]

    sigma: dict[Dart, Dart] = {}
    for rotation in rotations.values():
        for i, dart in enumerate(rotation):
            sigma[dart] = rotation[(i + 1) % len(rotation)]

    # Face permutation phi = sigma o alpha.
    phi = {dart: sigma[alpha[dart]] for dart in alpha}
    unseen = set(phi)
    face_cycles: list[set[Dart]] = []
    while unseen:
        start = next(iter(unseen))
        cycle: set[Dart] = set()
        current = start
        while current not in cycle:
            cycle.add(current)
            unseen.discard(current)
            current = phi[current]
        if current != start:
            return ["face permutation did not decompose into disjoint cycles"]
        face_cycles.append(cycle)

    # Connected components of the underlying graph.
    parent: dict[Vertex, Vertex] = {v: v for v in rotations}

    def find(v: Vertex) -> Vertex:
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    def union(a: Vertex, b: Vertex) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for da, db in edge_pairs:
        union(vertex_of_dart[da], vertex_of_dart[db])

    vertices_by_component: dict[Vertex, set[Vertex]] = defaultdict(set)
    edges_by_component: dict[Vertex, int] = defaultdict(int)
    for vertex in rotations:
        vertices_by_component[find(vertex)].add(vertex)
    for da, _ in edge_pairs:
        edges_by_component[find(vertex_of_dart[da])] += 1

    faces_by_component: dict[Vertex, int] = defaultdict(int)
    for face in face_cycles:
        representative = next(iter(face))
        faces_by_component[find(vertex_of_dart[representative])] += 1

    errors: list[str] = []
    for root, vertices in vertices_by_component.items():
        v_count = len(vertices)
        e_count = edges_by_component[root]
        f_count = faces_by_component[root]
        numerator = 2 - v_count + e_count - f_count
        if numerator < 0 or numerator % 2:
            errors.append(
                f"component {root} has invalid orientable Euler characteristic "
                f"(V={v_count}, E={e_count}, F={f_count})"
            )
        elif numerator != 0:
            genus = numerator // 2
            errors.append(
                f"component {root} has genus {genus}; disk-planar realization requires genus 0"
            )

    # Consistency check for a face that is forced by the construction:
    # phi(boundary_out[i]) = boundary_out[i+1]. A face cycle traverses
    # one dart per boundary edge, not both darts. This check catches coding
    # inconsistencies; it is not an independent obstruction on valid input.
    # With the chosen rotations, these are the darts directed along the
    # prescribed counter-clockwise boundary cycle.
    boundary_face_darts = set(boundary_out.values())
    boundary_faces = [face for face in face_cycles if face & boundary_face_darts]
    if len(boundary_faces) != 1 or boundary_faces[0] != boundary_face_darts:
        errors.append("prescribed boundary cycle is not a single distinguished face")

    return errors
