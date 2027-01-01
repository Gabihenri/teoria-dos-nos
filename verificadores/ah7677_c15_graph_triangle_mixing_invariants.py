#!/usr/bin/env python3
"""AH.7.677-C15: new finite graph invariants from the certified AH.676 graphs."""
from collections import Counter, deque
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
data = runpy.run_path(str(ROOT / "verificadores/ah7676_c15_independent_cramer_adjacency_audit.py"))

def analyze(name, adj):
    vertices = set(adj)
    seen = set()
    components = []
    for root in sorted(vertices, key=repr):
        if root in seen:
            continue
        queue = [root]
        seen.add(root)
        component = []
        while queue:
            u = queue.pop()
            component.append(u)
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
        components.append(component)

    triangles_by_vertex = Counter()
    triangles = set()
    edge_degree_pairs = Counter()
    for u in adj:
        for v in adj[u]:
            if repr(u) < repr(v):
                edge_degree_pairs[tuple(sorted((len(adj[u]), len(adj[v]))))] += 1
            common = adj[u] & adj[v]
            for w in common:
                if repr(v) < repr(w):
                    triangles.add(frozenset((u, v, w)))
    for tri in triangles:
        for u in tri:
            triangles_by_vertex[u] += 1

    triangle_degrees = Counter(triangles_by_vertex.get(u, 0) for u in vertices)
    wedge_count = sum(d * (d - 1) // 2 for d in map(len, adj.values()))
    closed_wedges = 3 * len(triangles)
    transitivity = (closed_wedges / wedge_count) if wedge_count else 0.0

    print(name, "component_sizes", sorted((len(c) for c in components), reverse=True))
    print(name, "triangle_count", len(triangles))
    print(name, "vertices_by_triangle_incidence", dict(sorted(triangle_degrees.items())))
    print(name, "edge_degree_pair_histogram", dict(sorted(edge_degree_pairs.items())))
    print(name, "wedges", wedge_count, "closed_wedges", closed_wedges,
          "transitivity", format(transitivity, ".12g"))
    assert sum(k * v for k, v in triangle_degrees.items()) == 3 * len(triangles)
    assert sum(edge_degree_pairs.values()) == sum(map(len, adj.values())) // 2
    print(name, "AH.677 PASS")

analyze("transported", data["gt"])
analyze("standard", data["gs"])
print("Scope: finite simple adjacency graphs only; no topological equivalence claim.")
