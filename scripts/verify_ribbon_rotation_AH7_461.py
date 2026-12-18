#!/usr/bin/env python3
"""Validate orientable ribbon rotation systems and their boundary cycles."""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "data" / "ribbon_rotation_fixtures_AH7_461.json"


class UnionFind:
    def __init__(self, items):
        self.parent = {x: x for x in items}

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[rb] = ra


def permutation_cycles(mapping):
    unseen = set(mapping)
    cycles = []
    while unseen:
        start = min(unseen)
        cycle = []
        current = start
        while current in unseen:
            unseen.remove(current)
            cycle.append(current)
            current = mapping[current]
        if current != start:
            raise ValueError("Permutation orbit did not close at its starting dart")
        cycles.append(cycle)
    return cycles


def analyze(system):
    vertices = system["vertices"]
    edges = system["edges"]
    if not vertices:
        raise ValueError("At least one vertex is required")
    if any(not cycle for cycle in vertices.values()):
        raise ValueError("Isolated vertices with empty rotations are not supported")

    sigma = {}
    dart_vertex = {}
    for vertex, cycle in vertices.items():
        if len(cycle) != len(set(cycle)):
            raise ValueError(f"Repeated dart in rotation at vertex {vertex}")
        for i, dart in enumerate(cycle):
            if dart in dart_vertex:
                raise ValueError(f"Dart {dart} occurs at more than one vertex")
            dart_vertex[dart] = vertex
            sigma[dart] = cycle[(i + 1) % len(cycle)]

    alpha = {}
    edge_ids = set()
    for edge in edges:
        if len(edge) != 2 or edge[0] == edge[1]:
            raise ValueError("Each edge must pair two distinct darts")
        a, b = edge
        if a in alpha or b in alpha:
            raise ValueError("A dart is paired by more than one edge")
        if a not in sigma or b not in sigma:
            raise ValueError("Edge references a dart absent from vertex rotations")
        alpha[a], alpha[b] = b, a
        edge_ids.add(frozenset((a, b)))

    if set(alpha) != set(sigma):
        missing = sorted(set(sigma) - set(alpha))
        raise ValueError(f"Unpaired darts: {missing}")

    phi = {dart: sigma[alpha[dart]] for dart in sigma}
    boundary_cycles = permutation_cycles(phi)

    uf = UnionFind(vertices)
    for a, b in edges:
        uf.union(dart_vertex[a], dart_vertex[b])

    component_vertices = defaultdict(set)
    component_edges = defaultdict(list)
    component_faces = defaultdict(list)
    for vertex in vertices:
        component_vertices[uf.find(vertex)].add(vertex)
    for edge in edges:
        component_edges[uf.find(dart_vertex[edge[0]])].append(edge)
    for face in boundary_cycles:
        roots = {uf.find(dart_vertex[d]) for d in face}
        if len(roots) != 1:
            raise ValueError("A boundary cycle crosses connected components")
        component_faces[roots.pop()].append(face)

    summaries = []
    for root, vs in component_vertices.items():
        es = component_edges[root]
        fs = component_faces[root]
        v_count, e_count, b_count = len(vs), len(es), len(fs)
        numerator = 2 - b_count - v_count + e_count
        if numerator < 0 or numerator % 2:
            raise ValueError("Invalid orientable surface Euler data")
        summaries.append({
            "vertices": sorted(vs),
            "V": v_count,
            "E": e_count,
            "boundary_cycles": [list(c) for c in fs],
            "b": b_count,
            "chi": v_count - e_count,
            "genus": numerator // 2,
        })
    summaries.sort(key=lambda item: item["vertices"])
    return {
        "convention": "phi = sigma o alpha",
        "boundary_cycles": [list(c) for c in boundary_cycles],
        "components": summaries,
        "component_count": len(summaries),
        "total_boundary_cycles": len(boundary_cycles),
        "genus_by_component": [c["genus"] for c in summaries],
    }


def main():
    data = json.loads(FIXTURES.read_text(encoding="utf-8"))
    assert data["convention"] == "phi = sigma o alpha"
    assert data["fixtures_are_synthetic"] is True
    for system in data["systems"]:
        result = analyze(system)
        expected = system["expected"]
        assert result["component_count"] == expected["components"], system["name"]
        assert result["total_boundary_cycles"] == expected["boundary_cycles"], system["name"]
        assert result["genus_by_component"] == expected["genus_by_component"], system["name"]
    print(f"Validated {len(data['systems'])} synthetic ribbon rotation fixtures.")


if __name__ == "__main__":
    main()
