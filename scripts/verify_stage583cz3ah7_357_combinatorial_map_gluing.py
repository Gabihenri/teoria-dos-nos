#!/usr/bin/env python3
"""AH.7.357: glue combinatorial-map patches by pairing boundary darts.

Each patch carries a rotation system on its vertices, internal edge pairs,
crossing pairings and over-strand decorations. Unpaired darts are declared
as boundary darts. Gluing pairs every boundary dart of the left patch with
exactly one boundary dart of the right patch; the resulting alpha involution
is validated together with sigma, tau, face-boundary cycles and planarity.

This is a boundary-dart gluing operation, not a general Reidemeister move
recognizer or an arbitrary surgery along boundary circles.
"""
from collections import deque


def _cycles(permutation):
    unseen, result = set(permutation), []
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
        queue, component = deque([root]), []
        while queue:
            vertex = queue.popleft()
            component.append(vertex)
            for neighbour in adjacency[vertex]:
                if neighbour in unseen:
                    unseen.remove(neighbour)
                    queue.append(neighbour)
        result.append(tuple(sorted(component)))
    return tuple(sorted(result))


def _inspect_patch(patch):
    rotations = patch["rotations"]
    edges = [tuple(edge) for edge in patch.get("edges", [])]
    darts = [d for edge in edges for d in edge]
    rotation_darts = [d for rotation in rotations.values() for d in rotation]
    if len(rotation_darts) != len(set(rotation_darts)):
        raise ValueError("a dart occurs in more than one vertex rotation")
    if len(darts) != len(set(darts)):
        raise ValueError("an internal dart occurs in more than one edge")
    if not set(darts).issubset(set(rotation_darts)):
        raise ValueError("internal edge dart is absent from vertex rotations")
    boundary = set(rotation_darts) - set(darts)
    if set(patch.get("boundary_darts", [])) != boundary:
        raise ValueError("declared boundary darts must be exactly the unpaired darts")
    if not rotations:
        raise ValueError("patch must contain at least one vertex")
    for vertex, rotation in rotations.items():
        if len(rotation) not in (2, 4) or len(set(rotation)) != len(rotation):
            raise ValueError("vertices must have valence 2 or 4 with distinct darts")
    crossings = patch.get("crossings", {})
    over = patch.get("over", {})
    if set(crossings) != {v for v, r in rotations.items() if len(r) == 4}:
        raise ValueError("every 4-valent vertex must have crossing data")
    if set(over) != set(crossings):
        raise ValueError("every crossing needs exactly one over-strand choice")
    for vertex, rotation in rotations.items():
        if len(rotation) == 4:
            pairs = [tuple(p) for p in crossings[vertex]]
            if len(pairs) != 2 or any(len(p) != 2 for p in pairs):
                raise ValueError("crossing must contain two pairs of darts")
            if set(pairs[0]) & set(pairs[1]) or set(pairs[0]) | set(pairs[1]) != set(rotation):
                raise ValueError("crossing pairs must partition the vertex darts")
            pos = {d: i for i, d in enumerate(rotation)}
            if any((pos[a] - pos[b]) % 4 != 2 for a, b in pairs):
                raise ValueError("crossing branches must be opposite")
            choice = tuple(over[vertex])
            if choice not in pairs and tuple(reversed(choice)) not in pairs:
                raise ValueError("over-strand must be one of the crossing branches")
    return boundary


def validate_closed_map(edges, rotations, crossings, over):
    darts = [d for edge in edges for d in edge]
    if not darts or len(darts) != len(set(darts)):
        raise ValueError("closed map darts must be nonempty and uniquely paired")
    if set(darts) != {d for rotation in rotations.values() for d in rotation}:
        raise ValueError("closed map has unpaired or missing darts")
    alpha = {}
    for a, b in edges:
        if a == b:
            raise ValueError("edge involution cannot have fixed darts")
        alpha[a], alpha[b] = b, a

    sigma, dart_vertex = {}, {}
    for vertex, rotation in rotations.items():
        if len(rotation) not in (2, 4) or len(set(rotation)) != len(rotation):
            raise ValueError("invalid vertex rotation")
        for i, dart in enumerate(rotation):
            if dart in dart_vertex:
                raise ValueError("dart belongs to multiple vertices")
            dart_vertex[dart] = vertex
            sigma[dart] = rotation[(i + 1) % len(rotation)]

    if set(crossings) != {v for v, r in rotations.items() if len(r) == 4}:
        raise ValueError("crossing decorations do not match 4-valent vertices")
    if set(over) != set(crossings):
        raise ValueError("over/under decorations are incomplete")

    tau = {}
    for vertex, rotation in rotations.items():
        if len(rotation) == 2:
            pairs = [(rotation[0], rotation[1])]
        else:
            pairs = [tuple(p) for p in crossings[vertex]]
            if len(pairs) != 2 or any(len(p) != 2 for p in pairs):
                raise ValueError("invalid crossing pairing")
            if set(pairs[0]) & set(pairs[1]) or set(pairs[0]) | set(pairs[1]) != set(rotation):
                raise ValueError("crossing pairs do not partition vertex darts")
            pos = {d: i for i, d in enumerate(rotation)}
            if any((pos[a] - pos[b]) % 4 != 2 for a, b in pairs):
                raise ValueError("crossing branches are not opposite")
            choice = tuple(over[vertex])
            if choice not in pairs and tuple(reversed(choice)) not in pairs:
                raise ValueError("invalid over-strand")
        for a, b in pairs:
            tau[a], tau[b] = b, a

    graph_adj = {v: set() for v in rotations}
    for a, b in edges:
        va, vb = dart_vertex[a], dart_vertex[b]
        graph_adj[va].add(vb)
        graph_adj[vb].add(va)
    graph_components = _components(rotations, graph_adj)

    phi = {d: sigma[alpha[d]] for d in darts}
    face_cycles = _cycles(phi)
    strand_adj = {d: {alpha[d], tau[d]} for d in darts}
    strand_components = _components(darts, strand_adj)

    V, E, C, F = len(rotations), len(edges), len(graph_components), len(face_cycles)
    lhs, rhs = V - E + F, 2 * C
    if lhs != rhs:
        raise ValueError("planar boundary-cycle relation V-E+F_boundary=2C fails")
    return {
        "vertices": V, "edges": E, "projection_components": C,
        "face_boundary_cycles": F, "strand_components": len(strand_components),
        "euler_boundary_lhs": lhs, "euler_boundary_rhs": rhs,
        "face_cycles": [list(c) for c in face_cycles],
        "strand_components_as_darts": [list(c) for c in strand_components],
    }


def glue_patches(left, right, boundary_pairs):
    left_boundary = _inspect_patch(left)
    right_boundary = _inspect_patch(right)
    left_vertices, right_vertices = set(left["rotations"]), set(right["rotations"])
    left_darts = {d for r in left["rotations"].values() for d in r}
    right_darts = {d for r in right["rotations"].values() for d in r}
    if left_vertices & right_vertices or left_darts & right_darts:
        raise ValueError("patch vertex and dart labels must be disjoint")
    pairs = [tuple(pair) for pair in boundary_pairs]
    if any(len(pair) != 2 for pair in pairs):
        raise ValueError("each gluing pair must contain one left and one right dart")
    if {a for a, _ in pairs} != left_boundary or {b for _, b in pairs} != right_boundary:
        raise ValueError("boundary pairing must bijectively match both patch boundaries")
    if len(pairs) != len(left_boundary):
        raise ValueError("each boundary dart must be glued exactly once")

    edges = [tuple(e) for e in left.get("edges", [])]
    edges += [tuple(e) for e in right.get("edges", [])]
    edges += pairs
    rotations = dict(left["rotations"])
    rotations.update(right["rotations"])
    crossings = dict(left.get("crossings", {}))
    crossings.update(right.get("crossings", {}))
    over = dict(left.get("over", {}))
    over.update(right.get("over", {}))
    result = validate_closed_map(edges, rotations, crossings, over)
    return {
        "map": {"edges": [list(e) for e in edges], "rotations": rotations,
                "crossings": {k: [list(p) for p in v] for k, v in crossings.items()},
                "over": {k: list(v) for k, v in over.items()}},
        "validation": result,
        "glued_boundary_pairs": [list(p) for p in pairs],
    }


def verify():
    left = {"edges": [], "rotations": {"L": ["l0", "l1"]},
            "boundary_darts": ["l0", "l1"], "crossings": {}, "over": {}}
    right = {"edges": [], "rotations": {"R": ["r0", "r1"]},
             "boundary_darts": ["r0", "r1"], "crossings": {}, "over": {}}
    glued = glue_patches(left, right, [("l0", "r0"), ("l1", "r1")])
    stats = glued["validation"]
    assert stats["vertices"] == 2 and stats["edges"] == 2
    assert stats["projection_components"] == 1
    assert stats["strand_components"] == 1
    assert stats["euler_boundary_lhs"] == stats["euler_boundary_rhs"] == 2
    return {
        "result": stats,
        "preserved": ["both vertex rotations", "all boundary darts paired once",
                      "strand continuation", "planar boundary-cycle relation"],
        "scope": "Actual alpha-pairing gluing of finite rotation-system patches; does not infer patches or recognize general Reidemeister moves.",
    }


if __name__ == "__main__":
    print(verify())
