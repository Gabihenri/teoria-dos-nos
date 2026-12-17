#!/usr/bin/env python3
"""AH.7.348: minimal combinatorial-map validator for plane knot projections.

This validates a rotation system and crossing decorations. It deliberately
does not infer such data from the AH set-family incidence masks.
"""
from collections import deque


def _cycles(permutation):
    unseen = set(permutation)
    cycles = []
    while unseen:
        start = min(unseen)
        cycle = []
        current = start
        while current in unseen:
            unseen.remove(current)
            cycle.append(current)
            current = permutation[current]
        if current != start:
            raise ValueError("face/rotation map is not a permutation cycle decomposition")
        cycles.append(tuple(cycle))
    return tuple(cycles)


def _components(vertices, adjacency):
    unseen = set(vertices)
    result = []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        queue = deque([root])
        component = []
        while queue:
            vertex = queue.popleft()
            component.append(vertex)
            for neighbour in adjacency[vertex]:
                if neighbour in unseen:
                    unseen.remove(neighbour)
                    queue.append(neighbour)
        result.append(tuple(sorted(component)))
    return tuple(sorted(result))


def validate_plane_diagram(edge_pairs, vertex_rotations, crossings, over_strands):
    """Validate a connected plane 4-valent projection with crossing data.

    Darts are integer labels. edge_pairs is the edge-end involution alpha.
    vertex_rotations maps vertex IDs to cyclically ordered incident darts.
    crossings maps crossing vertex IDs to its two opposite-dart pairs.
    over_strands maps each crossing to exactly one of those pairs.
    """
    darts = [dart for pair in edge_pairs for dart in pair]
    if len(darts) != len(set(darts)):
        raise ValueError("each dart must occur in exactly one edge pair")
    if set(darts) != {d for rotation in vertex_rotations.values() for d in rotation}:
        raise ValueError("edge darts and vertex-rotation darts must coincide")
    if not darts:
        raise ValueError("diagram must contain at least one edge dart")

    alpha = {}
    for a, b in edge_pairs:
        if a == b:
            raise ValueError("edge pairing cannot pair a dart with itself")
        alpha[a] = b
        alpha[b] = a

    sigma = {}
    dart_vertex = {}
    for vertex, rotation in vertex_rotations.items():
        if len(rotation) not in (2, 4):
            raise ValueError("each projection vertex must have valence 2 or 4")
        if len(set(rotation)) != len(rotation):
            raise ValueError("rotation at a vertex must contain distinct darts")
        for i, dart in enumerate(rotation):
            if dart in dart_vertex:
                raise ValueError("a dart belongs to exactly one vertex")
            dart_vertex[dart] = vertex
            sigma[dart] = rotation[(i + 1) % len(rotation)]

    if set(crossings) != {v for v, r in vertex_rotations.items() if len(r) == 4}:
        raise ValueError("crossing data must be supplied for every 4-valent vertex")
    if set(over_strands) != set(crossings):
        raise ValueError("one over-strand choice is required at every crossing")

    tau = {}
    for vertex, rotation in vertex_rotations.items():
        if len(rotation) == 2:
            pairs = [(rotation[0], rotation[1])]
        else:
            pairs = [tuple(crossings[vertex][0]), tuple(crossings[vertex][1])]
            if any(len(pair) != 2 for pair in pairs):
                raise ValueError("each crossing strand must pair two opposite darts")
            if set(pairs[0]) & set(pairs[1]) or set(pairs[0]) | set(pairs[1]) != set(rotation):
                raise ValueError("crossing strands must partition the four incident darts")
            positions = {dart: i for i, dart in enumerate(rotation)}
            for a, b in pairs:
                if (positions[a] - positions[b]) % 4 != 2:
                    raise ValueError("crossing strands must use opposite cyclic positions")
        for a, b in pairs:
            tau[a] = b
            tau[b] = a
        if vertex in crossings:
            over = tuple(over_strands[vertex])
            if over not in pairs and tuple(reversed(over)) not in pairs:
                raise ValueError("over-strand must be one of the two crossing strands")

    # A connected projection graph: vertices are projection vertices,
    # edge pairs connect the vertices carrying their two darts.
    adjacency = {v: set() for v in vertex_rotations}
    for a, b in edge_pairs:
        va, vb = dart_vertex[a], dart_vertex[b]
        adjacency[va].add(vb)
        adjacency[vb].add(va)
    graph_components = _components(vertex_rotations, adjacency)
    if len(graph_components) != 1:
        raise ValueError("projection graph must be connected")

    # Faces are cycles of phi = sigma o alpha.
    phi = {dart: sigma[alpha[dart]] for dart in alpha}
    faces = _cycles(phi)
    vertices = len(vertex_rotations)
    edges = len(edge_pairs)
    face_count = len(faces)
    euler = vertices - edges + face_count
    if euler != 2:
        raise ValueError("rotation system is not a cellular embedding on the sphere (Euler != 2)")

    # A strand component is a connected component of the graph whose
    # nodes are darts and whose edges alternate edge continuation alpha
    # and passage-through-vertex tau.
    strand_adjacency = {dart: {alpha[dart], tau[dart]} for dart in alpha}
    strand_components = _components(alpha, strand_adjacency)

    return {
        "vertices": vertices,
        "edges": edges,
        "faces": face_count,
        "euler_characteristic": euler,
        "crossings": len(crossings),
        "projection_components": len(graph_components),
        "strand_components": len(strand_components),
        "strand_components_as_darts": [list(component) for component in strand_components],
        "face_cycles": [list(cycle) for cycle in faces],
        "scope": "Combinatorial plane-diagram validation only; not an isotopy or knot-invariant computation.",
    }


def one_crossing_unknot_projection():
    # One 4-valent vertex with two loop edges. The two opposite pairs
    # describe the two local branches; the selected pair passes over.
    return validate_plane_diagram(
        edge_pairs=[(0, 1), (2, 3)],
        vertex_rotations={0: [0, 1, 2, 3]},
        crossings={0: [(0, 2), (1, 3)]},
        over_strands={0: (0, 2)},
    )


if __name__ == "__main__":
    print(one_crossing_unknot_projection())
