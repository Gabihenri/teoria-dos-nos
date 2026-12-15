#!/usr/bin/env python3
"""Enumerate rotation systems for the Meilhan Borromean Gauss diagram.

Darts are the incoming/outgoing half-edges at each U/O encounter.  alpha
pairs the outgoing dart of one encounter to the incoming dart of the next
encounter along an oriented component.  sigma is a local cyclic order at each
4-valent crossing. Faces are cycles of sigma o alpha.
"""
from collections import deque

WORDS = {
    1: (("C6", "U"), ("C2", "O"), ("C1", "U"), ("C4", "O")),
    2: (("C4", "U"), ("C3", "O"), ("C2", "U"), ("C5", "O")),
    3: (("C5", "U"), ("C1", "O"), ("C3", "U"), ("C6", "O")),
}
CROSSINGS = ("C1", "C2", "C3", "C4", "C5", "C6")
KINDS = ("U", "O")


def dart(crossing, kind, side):
    return f"{crossing}_{kind}_{side}"


def build_alpha():
    alpha = {}
    for word in WORDS.values():
        for i, (crossing, kind) in enumerate(word):
            nxt, nxt_kind = word[(i + 1) % len(word)]
            a = dart(crossing, kind, "out")
            b = dart(nxt, nxt_kind, "in")
            assert a not in alpha and b not in alpha
            alpha[a], alpha[b] = b, a
    return alpha


def cycles(permutation, universe):
    unseen = set(universe)
    result = []
    while unseen:
        start = min(unseen)
        orbit = []
        x = start
        while x in unseen:
            unseen.remove(x)
            orbit.append(x)
            x = permutation[x]
        assert x == start
        result.append(tuple(orbit))
    return result


def rotation_for(mask):
    sigma = {}
    for i, crossing in enumerate(CROSSINGS):
        # Two possible cyclic orders, differing by reversal while preserving
        # the opposite pairs U_in/U_out and O_in/O_out.
        if (mask >> i) & 1:
            order = (
                dart(crossing, "U", "in"),
                dart(crossing, "O", "out"),
                dart(crossing, "U", "out"),
                dart(crossing, "O", "in"),
            )
        else:
            order = (
                dart(crossing, "U", "in"),
                dart(crossing, "O", "in"),
                dart(crossing, "U", "out"),
                dart(crossing, "O", "out"),
            )
        for j, item in enumerate(order):
            sigma[item] = order[(j + 1) % 4]
    return sigma


def graph_edges(alpha):
    edges = set()
    for a, b in alpha.items():
        if a < b:
            ca, cb = a.split("_")[0], b.split("_")[0]
            edges.add(tuple(sorted((ca, cb))))
    return edges


def is_connected(edges):
    adjacency = {v: set() for v in CROSSINGS}
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    reached = set()
    queue = deque([CROSSINGS[0]])
    while queue:
        v = queue.popleft()
        if v in reached:
            continue
        reached.add(v)
        queue.extend(adjacency[v] - reached)
    return len(reached) == len(CROSSINGS), adjacency


def face_data(mask):
    universe = [dart(c, k, s) for c in CROSSINGS
                for k in KINDS for s in ("in", "out")]
    alpha = build_alpha()
    sigma = rotation_for(mask)
    phi = {d: sigma[alpha[d]] for d in universe}
    result = []
    for orbit in cycles(phi, universe):
        result.append({
            "darts": list(orbit),
            "crossing_walk": [item.split("_")[0] for item in orbit],
            "length": len(orbit),
        })
    return result


def mirror_face_audit():
    left, right = face_data(7), face_data(56)
    assert len(left) == len(right) == 8
    assert sorted(x["length"] for x in left) == [3] * 8
    assert sorted(x["length"] for x in right) == [3] * 8
    # Reversing every local cyclic order exchanges the two rotation systems.
    assert rotation_for(7) != rotation_for(56)
    return left, right


def main():
    universe = [dart(c, k, s) for c in CROSSINGS
                for k in KINDS for s in ("in", "out")]
    assert len(universe) == 24
    alpha = build_alpha()
    assert len(alpha) == 24
    edges = graph_edges(alpha)
    assert len(edges) == 12
    connected, adjacency = is_connected(edges)
    assert connected
    assert all(len(adjacency[v]) == 4 for v in CROSSINGS)

    planar = []
    all_systems = []
    for mask in range(1 << len(CROSSINGS)):
        sigma = rotation_for(mask)
        phi = {d: sigma[alpha[d]] for d in universe}
        face_cycles = cycles(phi, universe)
        chi = len(CROSSINGS) - len(edges) + len(face_cycles)
        record = {
            "mask": mask,
            "face_count": len(face_cycles),
            "euler_characteristic": chi,
            "face_lengths": sorted(map(len, face_cycles)),
        }
        all_systems.append(record)
        if chi == 2:
            assert all(length == 3 for length in record["face_lengths"])
            planar.append(record)

    expected_missing = {("C1", "C6"), ("C2", "C4"), ("C3", "C5")}
    complete_pairs = {
        tuple(sorted((a, b)))
        for i, a in enumerate(CROSSINGS)
        for b in CROSSINGS[i + 1:]
    }
    assert complete_pairs - edges == expected_missing
    assert len(planar) == 2
    assert {r["mask"] for r in planar} == {7, 56}
    assert all(r["face_count"] == 8 for r in planar)
    assert all(r["euler_characteristic"] == 2 for r in planar)

    print("24 darts paired into 12 edges: PASS")
    print("Underlying graph connected, 6 vertices, 12 edges, degree 4: PASS")
    print("Underlying graph is K6 minus matching {(C1,C6),(C2,C4),(C3,C5)}: PASS")
    print("All 64 local rotation systems enumerated: PASS")
    print("Exactly two sphere rotation systems found (mirror pair), masks 7 and 56: PASS")
    print("Each sphere embedding has 8 triangular faces: PASS")
    print("Euler characteristic V-E+F = 6-12+8 = 2: PASS")
    print("This certifies planarity of the encoded 4-valent graph, not isotopy to the triangulation.")
    left_faces, right_faces = mirror_face_audit()
    print("Explicit face boundaries for both mirror systems: PASS")
    print("Mask 7 face cycles:", left_faces)
    print("Mask 56 face cycles:", right_faces)

if __name__ == "__main__":
    main()
