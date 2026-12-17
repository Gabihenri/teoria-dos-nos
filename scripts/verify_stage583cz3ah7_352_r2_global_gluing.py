#!/usr/bin/env python3
"""AH.7.352: glue a canonical R2 disk patch into a closed plane map.

The global fixtures are explicit rotation systems. The crossing-free side
has two disjoint projected circles; the bigon side has two crossings joining
the two strands. We validate the permutation data and the planar Euler
relation V-E+F = 2*C for these possibly disconnected plane graphs.
"""


def _cycles(permutation):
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
            raise ValueError("permutation does not decompose into cycles")
        result.append(tuple(cycle))
    return tuple(result)


def _components(vertices, adjacency):
    unseen, result = set(vertices), []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        stack, comp = [root], []
        while stack:
            v = stack.pop()
            comp.append(v)
            for w in adjacency[v]:
                if w in unseen:
                    unseen.remove(w)
                    stack.append(w)
        result.append(tuple(sorted(comp)))
    return tuple(sorted(result))


def two_disjoint_circles():
    return {
        "edge_pairs": [(0, 1), (2, 3)],
        "vertex_rotations": {0: [0, 1], 1: [2, 3]},
        "crossings": {},
        "over_strands": {},
    }


def global_r2_bigon():
    return {
        "edge_pairs": [(0, 2), (1, 3), (4, 6), (5, 7)],
        "vertex_rotations": {0: [0, 1, 4, 5], 1: [3, 2, 7, 6]},
        "crossings": {0: [(0, 4), (1, 5)], 1: [(3, 7), (2, 6)]},
        "over_strands": {0: (0, 4), 1: (2, 6)},
    }


def validate_global_map(diagram):
    edges = diagram["edge_pairs"]
    rotations = diagram["vertex_rotations"]
    crossings = diagram["crossings"]
    over = diagram["over_strands"]
    darts = [d for edge in edges for d in edge]
    if not darts or len(darts) != len(set(darts)):
        raise ValueError("edge darts must be nonempty and unique")
    if set(darts) != {d for r in rotations.values() for d in r}:
        raise ValueError("edge and vertex dart sets differ")
    alpha, sigma, dart_vertex = {}, {}, {}
    for a, b in edges:
        if a == b:
            raise ValueError("edge involution cannot fix a dart")
        alpha[a], alpha[b] = b, a
    for v, rotation in rotations.items():
        if len(rotation) not in (2, 4) or len(set(rotation)) != len(rotation):
            raise ValueError("vertices must have valence 2 or 4 with distinct darts")
        for i, d in enumerate(rotation):
            if d in dart_vertex:
                raise ValueError("dart belongs to multiple vertices")
            dart_vertex[d] = v
            sigma[d] = rotation[(i + 1) % len(rotation)]
    if set(crossings) != {v for v, r in rotations.items() if len(r) == 4}:
        raise ValueError("every 4-valent vertex must be decorated as a crossing")
    if set(over) != set(crossings):
        raise ValueError("each crossing needs one over-strand")
    tau = {}
    for v, r in rotations.items():
        if len(r) == 2:
            pairs = [(r[0], r[1])]
        else:
            pairs = [tuple(p) for p in crossings[v]]
            if len(pairs) != 2 or any(len(p) != 2 for p in pairs):
                raise ValueError("crossing must have two strand pairs")
            if set(pairs[0]) & set(pairs[1]) or set(pairs[0]) | set(pairs[1]) != set(r):
                raise ValueError("crossing pairs must partition incident darts")
            pos = {d: i for i, d in enumerate(r)}
            if any((pos[a] - pos[b]) % 4 != 2 for a, b in pairs):
                raise ValueError("crossing strands must be opposite in cyclic order")
            if tuple(over[v]) not in pairs and tuple(reversed(over[v])) not in pairs:
                raise ValueError("over-strand must be one crossing pair")
        for a, b in pairs:
            tau[a], tau[b] = b, a
    adjacency = {v: set() for v in rotations}
    for a, b in edges:
        va, vb = dart_vertex[a], dart_vertex[b]
        adjacency[va].add(vb)
        adjacency[vb].add(va)
    graph_components = _components(rotations, adjacency)
    phi = {d: sigma[alpha[d]] for d in darts}
    faces = _cycles(phi)
    vertices, edge_count, face_count = len(rotations), len(edges), len(faces)
    euler = vertices - edge_count + face_count
    if euler != 2 * len(graph_components):
        raise ValueError("rotation system fails planar Euler relation V-E+F=2C")
    strand_adjacency = {d: {alpha[d], tau[d]} for d in darts}
    strand_components = _components(darts, strand_adjacency)
    return {
        "vertices": vertices, "edges": edge_count, "face_cycles": face_count,
        "projection_components": len(graph_components),
        "strand_components": len(strand_components),
        "euler_expression": euler,
        "planar_euler_rhs": 2 * len(graph_components),
    }


def verify():
    before = validate_global_map(two_disjoint_circles())
    after = validate_global_map(global_r2_bigon())
    assert before["strand_components"] == after["strand_components"] == 2
    assert before["face_cycles"] == after["face_cycles"] == 4
    assert before["euler_expression"] == before["planar_euler_rhs"] == 4
    assert after["euler_expression"] == after["planar_euler_rhs"] == 2
    assert before["projection_components"] == 2
    assert after["projection_components"] == 1
    assert len(two_disjoint_circles()["crossings"]) == 0
    assert len(global_r2_bigon()["crossings"]) == 2
    return {"before": before, "after_r2": after,
            "preserved": ["two closed strand components", "four face boundary cycles"],
            "changed": ["projection graph components: 2 to 1", "crossings: 0 to 2",
                        "Euler expression follows 2C for the two rotation systems"],
            "scope": "Explicit global fixtures only; not an arbitrary patch-substitution algorithm."}


if __name__ == "__main__":
    print(verify())
