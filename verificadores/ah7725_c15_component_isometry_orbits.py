#!/usr/bin/env python3
"""AH.7.725-C15: component-level invariants and images under all 384 cube isometries."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
# Reuse the exact rational geometry and corrected unit-cube convention certified in AH.675.
base_run = runpy.run_path(str(ROOT / "verificadores/ah7675_c15_adjacency_graph_isometry_orbits.py"))
build_graph = base_run["build_graph"]
invariants = base_run["invariants"]
image_graph = base_run["image_graph"]
transform_plane = base_run["transform_plane"]
cube_boundary = base_run["cube_boundary"]
Tp, Sp = base_run["Tp"], base_run["Sp"]

def connected_components(adj):
    unseen = set(adj)
    out = []
    while unseen:
        root = min(unseen, key=repr)
        unseen.remove(root)
        comp = {root}
        todo = [root]
        while todo:
            u = todo.pop()
            for v in adj[u]:
                if v in unseen:
                    unseen.remove(v)
                    comp.add(v)
                    todo.append(v)
        out.append(comp)
    return out

def induced_component(nodes, adj, component):
    sub_nodes = {v: nodes[v] for v in component}
    sub_adj = {v: set(adj[v]) & component for v in component}
    return sub_nodes, sub_adj

def canonical_graph(nodes, adj):
    node_set = tuple(sorted(nodes, key=repr))
    edge_set = tuple(sorted(
        tuple(sorted((u, v), key=repr))
        for u in adj for v in adj[u] if repr(u) < repr(v)
    , key=repr))
    return node_set, edge_set

def analyze_component(name, planes, expected_vertices, expected_edges):
    nodes, adj, witnesses = build_graph(planes, cube_boundary)
    comps = connected_components(adj)
    nontrivial = [c for c in comps if len(c) > 1]
    assert len(nontrivial) == 1, (name, [len(c) for c in comps])
    component = nontrivial[0]
    cnodes, cadj = induced_component(nodes, adj, component)
    base_inv = invariants(cadj)
    assert base_inv["vertices"] == expected_vertices, (name, base_inv)
    assert base_inv["edges"] == expected_edges, (name, base_inv)
    assert base_inv["component_sizes"] == (expected_vertices,)
    assert all(cadj[v] for v in cadj)

    images = set()
    stabilizer = 0
    image_invariant_histogram = Counter()
    for perm in permutations(range(4)):
        for signs in product((-1, 1), repeat=4):
            mapped, image_adj = image_graph(cnodes, cadj, perm, signs)
            inv = invariants(image_adj)
            assert inv == base_inv, (name, perm, signs, inv, base_inv)
            key = canonical_graph(set(mapped.values()), image_adj)
            images.add(key)
            image_invariant_histogram[tuple(sorted(inv.items(), key=repr))] += 1
            if key == canonical_graph(cnodes, cadj):
                stabilizer += 1

    orbit = len(images)
    assert orbit * stabilizer == 384, (name, orbit, stabilizer)
    assert sum(image_invariant_histogram.values()) == 384
    print(name, "component invariants:", base_inv)
    print(name, "isolated vertices excluded:", len(nodes) - len(component))
    print(name, "distinct component images:", orbit)
    print(name, "component stabilizer:", stabilizer)
    print(name, "orbit-stabilizer:", orbit, "*", stabilizer, "=", orbit * stabilizer)
    return base_inv, orbit, stabilizer

transported = analyze_component("transported / unique nontrivial component", Tp, 10, 30)
standard = analyze_component("standard / unique nontrivial component", Sp, 23, 156)
assert transported[0] != standard[0]
print("SIGNED CUBE ISOMETRIES CHECKED PER COMPONENT:", 24 * 16)
print("PASS: component invariants and all component images verified exactly.")
print("Scope: connected components of finite pair-intersection graphs in adapted cube coordinates.")
print("No inference about topological equivalence/inequivalence or the Whitehead class of C15.")
