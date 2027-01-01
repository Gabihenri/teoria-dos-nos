#!/usr/bin/env python3
"""AH.7.675-C15: exact adjacency-graph invariants and images under 384 cube isometries."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
geo = runpy.run_path(str(ROOT / "verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
base = geo["base"]
P = base["P"]
solve4 = base["solve4"]
Tp, Sp = geo["Tp"], geo["Sp"]

def y_normal(n):
    # x=P y, hence n^T x=(P^T n)^T y.
    return tuple(sum(P[i][j] * Q(n[i]) for i in range(4)) for j in range(4))

def plane_key(plane):
    n, k = plane
    n = tuple(Q(x) for x in n)
    k = Q(k)
    first = next(x for x in n if x)
    return tuple(x / first for x in n), k / first

def to_cube_planes(planes):
    out = {}
    for n, k in planes:
        p = (y_normal(n), Q(k))
        out.setdefault(plane_key(p), p)
    return out

axes = tuple(tuple(Q(int(i == j)) for j in range(4)) for i in range(4))
cube_boundary = tuple(
    (axes[i], Q(k)) for i in range(4) for k in (0, 2)
)
boundary_keys = {plane_key(p) for p in cube_boundary}

def inside_cube(x):
    return x is not None and all(Q(0) <= z <= Q(1) for z in x)

def build_graph(planes):
    all_planes = to_cube_planes(planes)
    nodes = {key: p for key, p in all_planes.items() if key not in boundary_keys}
    node_keys = set(nodes)
    adj = {key: set() for key in node_keys}
    witnesses = Counter()
    for ka, kb in combinations(sorted(node_keys), 2):
        pa, pb = nodes[ka], nodes[kb]
        for r, s in combinations(cube_boundary, 2):
            x = solve4((pa, pb, r, s))
            if inside_cube(x):
                adj[ka].add(kb)
                adj[kb].add(ka)
                witnesses[(ka, kb)] += 1
    return nodes, adj, witnesses

def components(adj):
    unseen = set(adj)
    sizes = []
    while unseen:
        start = min(unseen, key=repr)
        unseen.remove(start)
        todo = [start]
        size = 1
        while todo:
            u = todo.pop()
            for v in adj[u]:
                if v in unseen:
                    unseen.remove(v)
                    todo.append(v)
                    size += 1
        sizes.append(size)
    return tuple(sorted(sizes, reverse=True))

def tarjan(adj):
    disc, low, parent = {}, {}, {}
    arts, bridges, blocks = set(), [], []
    clock, stack = 0, []
    def dfs(u):
        nonlocal clock
        clock += 1
        disc[u] = low[u] = clock
        children = 0
        for v in sorted(adj[u], key=repr):
            if v not in disc:
                parent[v] = u
                children += 1
                stack.append((u, v))
                dfs(v)
                low[u] = min(low[u], low[v])
                if low[v] >= disc[u]:
                    if u in parent or children > 1:
                        arts.add(u)
                    block = []
                    while stack:
                        e = stack.pop()
                        block.append(e)
                        if e == (u, v):
                            break
                    blocks.append(block)
                if low[v] > disc[u]:
                    bridges.append((u, v))
            elif parent.get(u) != v and disc[v] < disc[u]:
                low[u] = min(low[u], disc[v])
                stack.append((u, v))
    for root in sorted(adj, key=repr):
        if root not in disc:
            dfs(root)
            if stack:
                blocks.append(stack[:])
                stack.clear()
    return arts, bridges, blocks

def invariants(adj):
    degrees = Counter(len(v) for v in adj.values())
    edges = sum(degrees.values()) // 2
    comps = components(adj)
    arts, bridges, blocks = tarjan(adj)
    block_vertex_sizes = Counter(len({z for e in b for z in e}) for b in blocks)
    block_edge_sizes = Counter(len(b) for b in blocks)
    return {
        "vertices": len(adj),
        "edges": edges,
        "degree_histogram": dict(sorted(degrees.items())),
        "component_sizes": comps,
        "component_count": len(comps),
        "cycle_rank": edges - len(adj) + len(comps),
        "articulation_count": len(arts),
        "bridge_count": len(bridges),
        "biconnected_block_count": len(blocks),
        "block_vertex_size_histogram": dict(sorted(block_vertex_sizes.items())),
        "block_edge_size_histogram": dict(sorted(block_edge_sizes.items())),
    }

def transform_plane(plane, perm, signs):
    n, k = plane
    nn = tuple(Q(signs[i]) * n[perm[i]] for i in range(4))
    # y'_i=y_{perm[i]} if sign +; y'_i=1-y_{perm[i]} if sign -.
    shift = sum(nn[i] for i in range(4) if signs[i] == -1)
    return nn, Q(k) + 2 * shift

def image_graph(nodes, adj, perm, signs):
    image_nodes = {old: plane_key(transform_plane(nodes[old], perm, signs)) for old in nodes}
    assert len(set(image_nodes.values())) == len(nodes), "isometry collapsed distinct planes"
    image_adj = {image_nodes[u]: {image_nodes[v] for v in adj[u]} for u in adj}
    assert sum(map(len, image_adj.values())) == sum(map(len, adj.values()))
    return image_nodes, image_adj

def analyze(name, planes, expected_nodes, expected_edges):
    nodes, adj, witness_counts = build_graph(planes)
    base_inv = invariants(adj)
    assert base_inv["vertices"] == expected_nodes, (name, base_inv)
    assert base_inv["edges"] == expected_edges, (name, base_inv)
    assert all(u not in adj[u] for u in adj)
    assert all(v in adj[u] for u in adj for v in adj[u])

    unique_node_images = set()
    unique_graph_images = set()
    stabilizer = 0
    for perm in permutations(range(4)):
        for signs in product((-1, 1), repeat=4):
            mapped, image_adj = image_graph(nodes, adj, perm, signs)
            inv = invariants(image_adj)
            assert inv == base_inv, (name, perm, signs, inv, base_inv)
            node_image = tuple(sorted(mapped.values(), key=repr))
            edge_image = tuple(sorted([
                tuple(sorted((mapped[u], mapped[v]), key=repr))
                for u in adj for v in adj[u] if repr(u) < repr(v)
            ], key=repr))
            graph_image = (node_image, edge_image)
            unique_node_images.add(node_image)
            unique_graph_images.add(graph_image)
            if graph_image == (
                tuple(sorted(nodes, key=repr)),
                tuple(sorted([
                    tuple(sorted((u, v), key=repr))
                    for u in adj for v in adj[u] if repr(u) < repr(v)
                ], key=repr))
            ):
                stabilizer += 1

    orbit = len(unique_graph_images)
    assert orbit * stabilizer == 384, (name, orbit, stabilizer)
    print(name, "base invariants:", base_inv)
    print(name, "unique node-set images:", len(unique_node_images))
    print(name, "unique graph images:", orbit)
    print(name, "graph stabilizer size:", stabilizer)
    print(name, "orbit-stabilizer product:", orbit * stabilizer)
    print(name, "intersection witnesses per edge histogram:",
          dict(sorted(Counter(witness_counts.values()).items())))
    return base_inv, orbit, stabilizer

transported = analyze("transported", Tp, 48, 24)
standard = analyze("standard", Sp, 28, 14)
assert transported[0] != standard[0]
print("SIGNED CUBE ISOMETRIES CHECKED:", 24 * 16)
print("PASS: exact graph invariants and all 384 images certified for both finite adjacency graphs.")
print("Scope: pair-intersection graphs of distinct non-boundary hyperplanes in the adapted 4-cube.")
print("No inference about the topology of the full arrangement complement or Whitehead torsion.")
