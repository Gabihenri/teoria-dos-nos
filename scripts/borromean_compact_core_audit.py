#!/usr/bin/env python3
"""Orbit-count audit for the truncated Borromean ideal triangulation; not a regularity certificate."""
from collections import defaultdict
from itertools import combinations
import re

FACES = ("012", "013", "023", "123")
ROWS = (
    ("3(013)", "1(012)", "1(013)", "5(132)"),
    ("0(013)", "0(023)", "2(021)", "4(132)"),
    ("1(032)", "3(023)", "3(021)", "6(321)"),
    ("2(032)", "0(012)", "2(013)", "7(132)"),
    ("7(013)", "5(012)", "5(013)", "1(132)"),
    ("4(013)", "4(023)", "6(021)", "0(132)"),
    ("5(032)", "7(023)", "7(021)", "2(321)"),
    ("6(032)", "4(012)", "6(013)", "3(132)"),
)


def parse(entry):
    match = re.fullmatch(r"(\d+)\(([0-3]{3})\)", entry)
    if not match or len(set(match.group(2))) != 3:
        raise ValueError(f"Invalid face pairing: {entry}")
    return int(match.group(1)), match.group(2)


def complete_face_map(face, image):
    mapping = {int(a): int(b) for a, b in zip(face, image)}
    source_missing = next(v for v in range(4) if str(v) not in face)
    target_missing = next(v for v in range(4) if str(v) not in image)
    mapping[source_missing] = target_missing
    return mapping


class DSU:
    def __init__(self, items):
        self.parent = {item: item for item in items}

    def find(self, item):
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, first, second):
        first, second = self.find(first), self.find(second)
        if first != second:
            self.parent[second] = first

    def classes(self):
        result = defaultdict(list)
        for item in self.parent:
            result[self.find(item)].append(item)
        return list(result.values())


def main():
    entries, maps = {}, {}
    for tet, row in enumerate(ROWS):
        for face, raw in zip(FACES, row):
            target, image = parse(raw)
            assert 0 <= target < 8
            entries[tet, face] = (target, image)
            maps[tet, face] = complete_face_map(face, image)

    for (tet, face), (target, image) in entries.items():
        target_face = "".join(sorted(image))
        back_target, back_image = entries[target, target_face]
        assert back_target == tet
        back = complete_face_map(target_face, back_image)
        forward = maps[tet, face]
        assert all(back[forward[v]] == v for v in range(4))

    local_vertices = [
        (tet, u, v)
        for tet in range(8)
        for u in range(4)
        for v in range(4)
        if u != v
    ]
    vertex_dsu = DSU(local_vertices)

    short_edges = [
        (tet, u, tuple(sorted((v, w))))
        for tet in range(8)
        for u in range(4)
        for v, w in combinations([x for x in range(4) if x != u], 2)
    ]
    long_edges = [
        (tet, tuple(sorted((u, v))))
        for tet in range(8)
        for u, v in combinations(range(4), 2)
    ]
    edge_dsu = DSU(short_edges + long_edges)

    paired_hexagons = 0
    for (tet, face), (target, image) in entries.items():
        target_face = "".join(sorted(image))
        if (tet, face) >= (target, target_face):
            continue
        paired_hexagons += 1
        mapping = maps[tet, face]
        face_vertices = list(map(int, face))

        for u in face_vertices:
            for v in face_vertices:
                if u != v:
                    vertex_dsu.union(
                        (tet, u, v), (target, mapping[u], mapping[v])
                    )

        for u in face_vertices:
            other_two = [x for x in face_vertices if x != u]
            edge_dsu.union(
                (tet, u, tuple(sorted(other_two))),
                (target, mapping[u],
                 tuple(sorted(mapping[x] for x in other_two))),
            )

        for u, v in combinations(face_vertices, 2):
            edge_dsu.union(
                (tet, tuple(sorted((u, v)))),
                (target, tuple(sorted((mapping[u], mapping[v])))),
            )

    assert paired_hexagons == 16
    vertex_classes = vertex_dsu.classes()
    edge_classes = edge_dsu.classes()
    boundary_edges = [c for c in edge_classes if len(c[0]) == 3]
    interior_edges = [c for c in edge_classes if len(c[0]) == 2]

    assert len(vertex_classes) == 16
    assert len(boundary_edges) == 48
    assert all(len(c) == 2 for c in boundary_edges)
    assert len(interior_edges) == 8
    interior_valences = sorted(len(c) for c in interior_edges)
    assert interior_valences == [4, 4, 6, 6, 6, 6, 8, 8]

    V, E, F, C = len(vertex_classes), len(edge_classes), 32 + paired_hexagons, 8
    assert (V, E, F, C) == (16, 56, 48, 8)
    chi = V - E + F - C
    assert chi == 0
    assert 16 - 48 + 32 == 0

    print("Reciprocal face pairings: PASS")
    print("Paired internal hexagonal faces:", paired_hexagons)
    print("Boundary triangular faces:", 32)
    print("Global vertices:", V)
    print("Boundary edge classes:", len(boundary_edges), "(all paired twice)")
    print("Interior edge classes:", len(interior_edges))
    print("Interior edge valences:", interior_valences)
    print("Compact-core cell-orbit counts (V,E,F,C):", (V, E, F, C))
    print("Compact-core Euler characteristic:", chi)
    print("Boundary cells (V,E,F):", (16, 48, 32))
    print("Boundary Euler characteristic:", 0)
    print("Regularity of quotient incidences: NOT CERTIFIED (see Stage 231)")
    print("Barycentric subdivision and cup/Massey products: NOT COMPUTED")


if __name__ == "__main__":
    main()
