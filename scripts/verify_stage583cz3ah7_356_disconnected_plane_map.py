#!/usr/bin/env python3
"""AH.7.356: general validator for possibly disconnected combinatorial plane diagrams.

Uses alpha (edge involution), sigma (vertex rotation), tau (strand passage).
The face-boundary permutation is phi = sigma o alpha. For a cellular
embedding of a graph with C connected components on the sphere:
V - E + F = 1 + C (equivalently V-E+F = 2-(C-1)).
The code reports face-boundary cycles separately from complementary regions:
for disconnected plane graphs, a face may have multiple boundary components.
"""
from collections import deque


def cycles(permutation):
    unseen = set(permutation)
    result = []
    while unseen:
        start = min(unseen)
        current, cycle = start, []
        while current in unseen:
            unseen.remove(current)
            cycle.append(current)
            current = permutation[current]
        if current != start:
            raise ValueError("permutation does not decompose into closed cycles")
        result.append(tuple(cycle))
    return tuple(result)


def components(vertices, adjacency):
    unseen, result = set(vertices), []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        queue, comp = deque([root]), []
        while queue:
            v = queue.popleft()
            comp.append(v)
            for w in adjacency[v]:
                if w in unseen:
                    unseen.remove(w)
                    queue.append(w)
        result.append(tuple(sorted(comp)))
    return tuple(sorted(result))


def validate_map(edge_pairs, rotations, crossings, over):
    darts = [d for edge in edge_pairs for d in edge]
    if not darts or len(darts) != len(set(darts)):
        raise ValueError("darts must be nonempty and occur in exactly one edge")
    if set(darts) != {d for rotation in rotations.values() for d in rotation}:
        raise ValueError("edge and rotation dart sets differ")
    alpha = {}
    for a, b in edge_pairs:
        if a == b:
            raise ValueError("edge involution cannot have fixed darts")
        alpha[a], alpha[b] = b, a

    sigma, dart_vertex = {}, {}
    for vertex, rotation in rotations.items():
        if len(rotation) not in (2, 4) or len(set(rotation)) != len(rotation):
            raise ValueError("vertices must have valence 2 or 4 with distinct darts")
        for i, dart in enumerate(rotation):
            if dart in dart_vertex:
                raise ValueError("each dart belongs to exactly one vertex")
            dart_vertex[dart] = vertex
            sigma[dart] = rotation[(i + 1) % len(rotation)]

    if set(crossings) != {v for v, r in rotations.items() if len(r) == 4}:
        raise ValueError("every 4-valent vertex must be decorated as a crossing")
    if set(over) != set(crossings):
        raise ValueError("each crossing needs exactly one over-strand choice")

    tau = {}
    for vertex, rotation in rotations.items():
        if len(rotation) == 2:
            pairs = [(rotation[0], rotation[1])]
        else:
            pairs = [tuple(pair) for pair in crossings[vertex]]
            if len(pairs) != 2 or any(len(p) != 2 for p in pairs):
                raise ValueError("crossing must contain two pairs of opposite darts")
            if set(pairs[0]) & set(pairs[1]) or set(pairs[0]) | set(pairs[1]) != set(rotation):
                raise ValueError("crossing pairs must partition incident darts")
            positions = {d: i for i, d in enumerate(rotation)}
            if any((positions[a] - positions[b]) % 4 != 2 for a, b in pairs):
                raise ValueError("crossing strands must be opposite in cyclic order")
            choice = tuple(over[vertex])
            if choice not in pairs and tuple(reversed(choice)) not in pairs:
                raise ValueError("over-strand is not one of the crossing branches")
        for a, b in pairs:
            tau[a], tau[b] = b, a

    graph_adj = {v: set() for v in rotations}
    for a, b in edge_pairs:
        va, vb = dart_vertex[a], dart_vertex[b]
        graph_adj[va].add(vb)
        graph_adj[vb].add(va)
    graph_components = components(rotations, graph_adj)

    phi = {d: sigma[alpha[d]] for d in darts}
    face_boundary_cycles = cycles(phi)
    strand_adj = {d: {alpha[d], tau[d]} for d in darts}
    strand_components = components(darts, strand_adj)

    V, E, C, F = len(rotations), len(edge_pairs), len(graph_components), len(face_boundary_cycles)
    euler_characteristic = V - E + F
    expected = 2 * C
    # F here counts boundary cycles, not complementary regions when C > 1.
    # For a disconnected planar graph, V-E+F_boundary = 2C.
    if euler_characteristic != expected:
        raise ValueError("planar boundary-cycle relation V-E+F_boundary=2C fails")

    return {
        "vertices": V, "edges": E, "face_boundary_cycles": F,
        "projection_components": C, "strand_components": len(strand_components),
        "euler_boundary_relation_lhs": euler_characteristic,
        "euler_boundary_relation_rhs": expected,
        "face_boundary_cycles_as_darts": [list(c) for c in face_boundary_cycles],
        "strand_components_as_darts": [list(c) for c in strand_components],
        "scope": "Combinatorial-map consistency and planar boundary-cycle count; not isotopy or knot invariant.",
    }


def verify():
    # Disjoint two-circle projection (two graph components).
    before = validate_map(
        [(0, 1), (2, 3)],
        {0: [0, 1], 1: [2, 3]},
        {}, {},
    )
    # Connected projection with two crossings and two strand components.
    after = validate_map(
        [(0, 2), (1, 3), (4, 6), (5, 7)],
        {0: [0, 1, 4, 5], 1: [3, 2, 7, 6]},
        {0: [(0, 4), (1, 5)], 1: [(3, 7), (2, 6)]},
        {0: (0, 4), 1: (2, 6)},
    )
    assert (before["projection_components"], before["strand_components"]) == (2, 2)
    assert (after["projection_components"], after["strand_components"]) == (1, 2)
    assert before["face_boundary_cycles"] == after["face_boundary_cycles"] == 4
    assert before["euler_boundary_relation_lhs"] == before["euler_boundary_relation_rhs"] == 4
    assert after["euler_boundary_relation_lhs"] == after["euler_boundary_relation_rhs"] == 2
    return {"disconnected": before, "connected": after,
            "preserved": ["two strand components", "four face-boundary cycles"],
            "interpretation": "The count F is boundary cycles of the ribbon graph, not the number of complementary regions for disconnected projections."}


if __name__ == "__main__":
    print(verify())
