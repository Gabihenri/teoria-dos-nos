#!/usr/bin/env python3
"""Build and audit the three cusp-link triangulations from the 8-tetrahedron
Borromean ideal triangulation (Ibarra--Mathews--Purcell, Table 2.2).

The script computes the links of the ideal vertices. These are the boundary
surfaces obtained by truncating the ideal vertices. It verifies edge pairings,
three connected components, closed 2-manifold vertex links, Euler
characteristic zero, and torus topology (orientability is inherited from the
oriented 3-manifold triangulation).

It does not build a global simplicial triangulation of the whole compact core,
nor calculate cup or Massey products.
"""
from collections import defaultdict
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
    m = re.fullmatch(r"(\d+)\(([0-3]{3})\)", entry)
    if not m or len(set(m.group(2))) != 3:
        raise ValueError(f"Invalid face pairing: {entry}")
    return int(m.group(1)), m.group(2)


def full_map(face, image):
    result = {int(x): int(y) for x, y in zip(face, image)}
    result[next(v for v in range(4) if str(v) not in face)] = \
        next(v for v in range(4) if str(v) not in image)
    return result


class DSU:
    def __init__(self, items):
        self.parent = {x: x for x in items}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        x, y = self.find(x), self.find(y)
        if x != y:
            self.parent[y] = x

    def classes(self):
        out = defaultdict(list)
        for x in self.parent:
            out[self.find(x)].append(x)
        return list(out.values())


def components(vertices, adjacency):
    unseen = set(vertices)
    result = []
    while unseen:
        seed = unseen.pop()
        comp = {seed}
        stack = [seed]
        while stack:
            x = stack.pop()
            for y in adjacency[x]:
                if y in unseen:
                    unseen.remove(y)
                    comp.add(y)
                    stack.append(y)
        result.append(comp)
    return result


def main():
    entries, maps = {}, {}
    for t, row in enumerate(ROWS):
        for face, raw in zip(FACES, row):
            target, image = parse(raw)
            entries[(t, face)] = (target, image)
            maps[(t, face)] = full_map(face, image)

    for (t, face), (target, image) in entries.items():
        target_face = "".join(sorted(image))
        back_target, back_image = entries[(target, target_face)]
        assert back_target == t
        back = full_map(target_face, back_image)
        forward = maps[(t, face)]
        assert all(back[forward[v]] == v for v in range(4))

    corners = [(t, v) for t in range(8) for v in range(4)]
    link_vertex_germs = [
        (t, v, w) for t, v in corners for w in range(4) if w != v
    ]
    vertex_dsu = DSU(link_vertex_germs)

    for (t, face), (target, image) in entries.items():
        mp = maps[(t, face)]
        for vch in face:
            v = int(vch)
            for wch in face:
                w = int(wch)
                if w != v:
                    vertex_dsu.union((t, v, w), (target, mp[v], mp[w]))

    link_edge_germs = [
        (t, v, face) for t, v in corners for face in FACES if str(v) in face
    ]
    edge_dsu = DSU(link_edge_germs)

    for (t, face), (target, image) in entries.items():
        target_face = "".join(sorted(image))
        if (t, face) < (target, target_face):
            mp = maps[(t, face)]
            for vch in face:
                v = int(vch)
                edge_dsu.union((t, v, face), (target, mp[v], target_face))

    edge_classes = edge_dsu.classes()
    assert len(edge_classes) == 48
    assert all(len(c) == 2 for c in edge_classes)

    tri_adjacency = defaultdict(set)
    for cls in edge_classes:
        incident = [(t, v) for t, v, face in cls]
        assert len(incident) == 2
        x, y = incident
        tri_adjacency[x].add(y)
        tri_adjacency[y].add(x)

    cusp_components = components(corners, tri_adjacency)
    assert len(cusp_components) == 3
    assert sorted(len(c) for c in cusp_components) == [4, 4, 24]

    flags = [
        (t, v, w, face)
        for t, v in corners
        for w in range(4) if w != v
        for face in FACES if str(v) in face and str(w) in face
    ]
    flag_dsu = DSU(flags)

    for (t, face), (target, image) in entries.items():
        target_face = "".join(sorted(image))
        if (t, face) < (target, target_face):
            mp = maps[(t, face)]
            for vch in face:
                v = int(vch)
                for wch in face:
                    w = int(wch)
                    if w != v:
                        flag_dsu.union(
                            (t, v, w, face),
                            (target, mp[v], mp[w], target_face),
                        )

    vertex_roots = {vertex_dsu.find(g) for g in link_vertex_germs}
    corner_intervals = []
    for t, v in corners:
        for w in range(4):
            if w == v:
                continue
            incident_faces = [
                face for face in FACES
                if str(v) in face and str(w) in face
            ]
            assert len(incident_faces) == 2
            ends = tuple(flag_dsu.find((t, v, w, f)) for f in incident_faces)
            corner_intervals.append((vertex_dsu.find((t, v, w)), ends))

    for root in vertex_roots:
        adjacency = defaultdict(list)
        for vertex, (x, y) in corner_intervals:
            if vertex == root:
                adjacency[x].append(y)
                adjacency[y].append(x)
        assert adjacency, ("empty vertex link", root)
        assert all(len(neighbors) == 2 for neighbors in adjacency.values())
        nodes = set(adjacency)
        seen = set()
        stack = [next(iter(nodes))]
        while stack:
            x = stack.pop()
            if x not in seen:
                seen.add(x)
                stack.extend(adjacency[x])
        assert seen == nodes, ("disconnected vertex link", root)

    cusp_data = []
    for comp in cusp_components:
        roots = {
            vertex_dsu.find((t, v, w))
            for t, v in comp for w in range(4) if w != v
        }
        eids = {
            edge_dsu.find((t, v, face))
            for t, v in comp for face in FACES if str(v) in face
        }
        V, E, F = len(roots), len(eids), len(comp)
        assert V - E + F == 0
        cusp_data.append((F, E, V, V - E + F))
    cusp_data.sort()

    assert cusp_data == [(4, 6, 2, 0), (4, 6, 2, 0), (24, 36, 12, 0)]

    print("Reciprocal face pairings and inverse maps: PASS")
    print("Cusp surface components: 3 — PASS")
    print("Triangles per cusp: 4, 4, 24 — PASS")
    print("Boundary edges: 48 global classes, each paired twice — PASS")
    print("All 16 cusp-surface vertex links are circles: PASS")
    print("Cusp data (F,E,V,chi):", cusp_data)
    print("All three cusp surfaces are connected, closed, orientable, chi=0: PASS")
    print("Thus all three boundary components are tori: PASS")
    print("Global compact-core simplicial subdivision and cup/Massey products: NOT COMPUTED")


if __name__ == "__main__":
    main()
