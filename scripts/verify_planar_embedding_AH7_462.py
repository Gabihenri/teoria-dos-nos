#!/usr/bin/env python3
"""Face-walk and sphere-embedding verifier for orientable rotation systems."""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "data" / "planar_embedding_fixtures_AH7_462.json"


class UnionFind:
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


def cycles_of(permutation):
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
            raise ValueError("Face permutation orbit failed to close")
        result.append(cycle)
    return result


def analyze(system):
    vertices, edges = system["vertices"], system["edges"]
    if not vertices or any(not darts for darts in vertices.values()):
        raise ValueError("Vertices must be nonempty and have nonempty rotations")
    sigma, dart_vertex = {}, {}
    for vertex, darts in vertices.items():
        if len(darts) != len(set(darts)):
            raise ValueError(f"Duplicate dart at vertex {vertex}")
        for i, dart in enumerate(darts):
            if dart in dart_vertex:
                raise ValueError(f"Dart {dart} belongs to multiple vertices")
            dart_vertex[dart] = vertex
            sigma[dart] = darts[(i + 1) % len(darts)]

    alpha = {}
    for edge in edges:
        if len(edge) != 2 or edge[0] == edge[1]:
            raise ValueError("Every edge must pair two distinct darts")
        x, y = edge
        if x not in sigma or y not in sigma:
            raise ValueError("Edge references an unknown dart")
        if x in alpha or y in alpha:
            raise ValueError("Dart paired more than once")
        alpha[x], alpha[y] = y, x
    if set(alpha) != set(sigma):
        raise ValueError("Every dart must be paired by exactly one edge")

    phi = {d: sigma[alpha[d]] for d in sigma}
    face_walks = cycles_of(phi)
    uf = UnionFind(vertices)
    for x, y in edges:
        uf.union(dart_vertex[x], dart_vertex[y])

    comp_v, comp_e, comp_f = defaultdict(set), defaultdict(int), defaultdict(list)
    for v in vertices:
        comp_v[uf.find(v)].add(v)
    for x, _ in edges:
        comp_e[uf.find(dart_vertex[x])] += 1
    for face in face_walks:
        roots = {uf.find(dart_vertex[d]) for d in face}
        if len(roots) != 1:
            raise ValueError("Face walk crosses connected components")
        comp_f[roots.pop()].append(face)

    components = []
    for root, vs in comp_v.items():
        v, e, f = len(vs), comp_e[root], len(comp_f[root])
        chi = v - e + f
        numerator = 2 - chi
        if numerator < 0 or numerator % 2:
            raise ValueError("Euler data incompatible with an orientable closed surface")
        genus = numerator // 2
        components.append({
            "vertices": sorted(vs), "V": v, "E": e, "F": f,
            "euler_characteristic": chi, "genus": genus,
            "faces": [list(face) for face in comp_f[root]],
            "planar": genus == 0
        })
    components.sort(key=lambda c: c["vertices"])
    return {
        "convention": "phi = sigma o alpha",
        "face_walks": [list(face) for face in face_walks],
        "components": components,
        "planar": all(c["planar"] for c in components)
    }


def main():
    data = json.loads(FIXTURES.read_text(encoding="utf-8"))
    assert data["convention"] == "phi = sigma o alpha"
    assert data["fixtures_are_synthetic"] is True
    for system in data["systems"]:
        result = analyze(system)
        assert result["planar"] is system["expected_planar"], system["name"]
        assert sum(c["F"] for c in result["components"]) == system["expected_faces"], system["name"]
        assert [c["genus"] for c in result["components"]] == system["expected_genus"], system["name"]
    print(f"Validated planar embeddings and face walks for {len(data['systems'])} synthetic systems.")


if __name__ == "__main__":
    main()
