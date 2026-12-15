#!/usr/bin/env python3
"""Exact combinatorial audit of the 8-tetrahedron Borromean ideal triangulation.

Face-pairing data transcribed from Ibarra--Mathews--Purcell, Table 2.2.
Checks: reciprocal face maps, orientation, ideal-vertex classes, edge classes,
edge valences, and the Euler characteristic of the ideal cell structure.

This does NOT construct a compact-core triangulation or compute cup/Massey products.
"""
from collections import Counter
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
EDGES = tuple((i, j) for i in range(4) for j in range(i + 1, 4))


def parse(entry):
    match = re.fullmatch(r"(\d+)\(([0-3]{3})\)", entry)
    if not match:
        raise ValueError(f"Bad face-pair entry: {entry}")
    target, image = int(match.group(1)), match.group(2)
    if len(set(image)) != 3:
        raise ValueError(f"Repeated vertex in face map: {entry}")
    return target, image


def full_map(source_face, image_face):
    mapping = {int(a): int(b) for a, b in zip(source_face, image_face)}
    source_missing = next(v for v in range(4) if str(v) not in source_face)
    target_missing = next(v for v in range(4) if str(v) not in image_face)
    mapping[source_missing] = target_missing
    return mapping


def parity(mapping):
    perm = [mapping[i] for i in range(4)]
    inversions = sum(perm[i] > perm[j]
                     for i in range(4) for j in range(i + 1, 4))
    return inversions % 2


class DSU:
    def __init__(self, items):
        self.parent = {item: item for item in items}

    def find(self, item):
        while self.parent[item] != item:
            self.parent[item] = self.parent[self.parent[item]]
            item = self.parent[item]
        return item

    def union(self, x, y):
        x, y = self.find(x), self.find(y)
        if x != y:
            self.parent[y] = x

    def classes(self):
        result = {}
        for item in self.parent:
            result.setdefault(self.find(item), []).append(item)
        return list(result.values())


def main():
    assert len(ROWS) == 8
    entries, maps = {}, {}
    for tet, row in enumerate(ROWS):
        assert len(row) == 4
        for face, entry in zip(FACES, row):
            target, image = parse(entry)
            assert 0 <= target < 8
            assert set(image).issubset(set("0123"))
            entries[(tet, face)] = (target, image)
            maps[(tet, face)] = full_map(face, image)

    for (tet, face), (target, image) in entries.items():
        target_face = "".join(sorted(image))
        reciprocal_target, reciprocal_image = entries[(target, target_face)]
        assert reciprocal_target == tet, (tet, face, target, target_face)
        reverse = full_map(target_face, reciprocal_image)
        forward = maps[(tet, face)]
        assert all(reverse[forward[v]] == v for v in range(4))

    parity_counts = Counter(parity(m) for m in maps.values())
    assert parity_counts == Counter({1: 32}), parity_counts

    vertex_dsu = DSU((tet, v) for tet in range(8) for v in range(4))
    edge_dsu = DSU((tet, edge) for tet in range(8) for edge in EDGES)

    for (tet, face), (target, image) in entries.items():
        mapping = maps[(tet, face)]
        for source_vertex, target_vertex in zip(face, image):
            vertex_dsu.union((tet, int(source_vertex)), (target, int(target_vertex)))
        face_vertices = set(map(int, face))
        for edge in EDGES:
            if set(edge).issubset(face_vertices):
                image_edge = tuple(sorted(mapping[v] for v in edge))
                edge_dsu.union((tet, edge), (target, image_edge))

    vertex_classes = vertex_dsu.classes()
    edge_classes = edge_dsu.classes()
    assert len(vertex_classes) == 3, len(vertex_classes)
    assert len(edge_classes) == 8, len(edge_classes)

    # Explicit cusp-vertex classes. Tetrahedra 0--3 subdivide the first
    # ideal octahedron; tetrahedra 4--7 subdivide the second.
    actual_cusps = sorted(tuple(sorted(cls)) for cls in vertex_classes)
    expected_cusps = sorted((
        tuple((tet, 0) for tet in range(4)),
        tuple((tet, 0) for tet in range(4, 8)),
        tuple((tet, vertex) for tet in range(8) for vertex in (1, 2, 3)),
    ))
    assert actual_cusps == expected_cusps, (actual_cusps, expected_cusps)

    edge_valences = sorted(len(cls) for cls in edge_classes)
    assert edge_valences == [4, 4, 6, 6, 6, 6, 8, 8], edge_valences

    # Ideal vertices are deleted: V=0, E=8, F=32/2=16, T=8.
    euler_characteristic = -len(edge_classes) + 32 // 2 - 8
    assert euler_characteristic == 0

    print("Face pairings: 32 face entries / 16 paired faces — PASS")
    print("Reciprocal face maps: PASS")
    print("All 32 full gluing permutations odd: PASS")
    print("Ideal vertex classes: 3 — PASS")
    print("Explicit cusp vertex classes: PASS", actual_cusps)
    print("Edge classes: 8 — PASS")
    print(f"Edge valences: {edge_valences} — PASS")
    print(f"Ideal cell Euler characteristic: {euler_characteristic} — PASS")
    print("Compact-core subdivision, Alexander–Whitney cup, and Massey product: NOT COMPUTED")


if __name__ == "__main__":
    main()
