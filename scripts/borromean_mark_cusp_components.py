#!/usr/bin/env python3
"""Mark the three boundary cusp components in the compact semisimplicial core.

Uses the face-pairing data as the single source of truth. A truncation
triangle is indexed by (tetrahedron, ideal vertex). Paired hexagons identify
such triangles whenever the ideal vertex lies in the paired face.
"""
from collections import defaultdict

from borromean_semisimplicial_core import FACES, ROWS, complete_face_map, parse


class DSU:
    def __init__(self, items):
        self.parent = {x: x for x in items}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[b] = a


def cusp_triangle_components():
    triangles = [(tet, vertex) for tet in range(8) for vertex in range(4)]
    dsu = DSU(triangles)
    for tet, row in enumerate(ROWS):
        for face, raw in zip(FACES, row):
            target, image = parse(raw)
            mapping = complete_face_map(face, image)
            for vertex in map(int, face):
                dsu.union((tet, vertex), (target, mapping[vertex]))

    components = defaultdict(list)
    for triangle in triangles:
        components[dsu.find(triangle)].append(triangle)
    return sorted(
        (tuple(sorted(group)) for group in components.values()),
        key=lambda group: (len(group), group),
    )


def main():
    components = cusp_triangle_components()
    sizes = sorted(map(len, components))
    assert sizes == [4, 4, 24], sizes

    strand = next(group for group in components if len(group) == 24)
    expected_strand = tuple(
        (tet, vertex) for tet in range(8) for vertex in (1, 2, 3)
    )
    assert strand == expected_strand, (strand, expected_strand)

    crossing_cusps = [group for group in components if len(group) == 4]
    assert crossing_cusps == [
        ((0, 0), (1, 0), (2, 0), (3, 0)),
        ((4, 0), (5, 0), (6, 0), (7, 0)),
    ]

    print("Boundary truncation triangles:", 32)
    print("Cusp component sizes:", sizes)
    print("Crossing-circle cusp A:", crossing_cusps[0])
    print("Crossing-circle cusp B:", crossing_cusps[1])
    print("Knot-strand cusp:", strand)
    print("Knot-strand triangles match the 24 (tet, v), v=1,2,3 records: PASS")


if __name__ == "__main__":
    main()
