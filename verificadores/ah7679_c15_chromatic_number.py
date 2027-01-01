#!/usr/bin/env python3
"""AH.7.679-C15: exact chromatic numbers by DSATUR backtracking."""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
data = runpy.run_path(str(ROOT / "verificadores/ah7676_c15_independent_cramer_adjacency_audit.py"))

def vertex_order(adj):
    return {v: i for i, v in enumerate(sorted(adj, key=repr))}

def greedy_upper(adj):
    colors = {}
    order = vertex_order(adj)
    for v in sorted(adj, key=lambda x: (-len(adj[x]), order[x])):
        forbidden = {colors[u] for u in adj[v] if u in colors}
        c = 0
        while c in forbidden:
            c += 1
        colors[v] = c
    return max(colors.values(), default=-1) + 1

def colorable(adj, k):
    colors = {}
    vertices = set(adj)
    order = vertex_order(adj)
    def visit():
        if len(colors) == len(vertices):
            return True
        uncolored = vertices - colors.keys()
        # DSATUR: maximum saturation, then degree, then stable vertex order.
        v = max(uncolored, key=lambda x: (len({colors[u] for u in adj[x] if u in colors}),
                                          len(adj[x]), -order[x]))
        forbidden = {colors[u] for u in adj[v] if u in colors}
        # Color symmetry: only existing colors and the next unused color.
        limit = min(k, max(colors.values(), default=-1) + 2)
        for c in range(limit):
            if c not in forbidden:
                colors[v] = c
                if visit():
                    return True
                del colors[v]
        return False
    return visit()

def clique_lower_bound(adj):
    # Exact maximum clique by branch-and-bound; graph sizes are <=48.
    best = 0
    def expand(candidates, size):
        nonlocal best
        if size + len(candidates) <= best:
            return
        while candidates:
            if size + len(candidates) <= best:
                return
            v = candidates.pop()
            nxt = [u for u in candidates if u in adj[v]]
            if not nxt:
                best = max(best, size + 1)
            else:
                expand(nxt, size + 1)
        best = max(best, size)
    expand(sorted(adj, key=lambda x: (len(adj[x]), repr(x))), 0)
    return best

def analyze(name, adj):
    assert all(v not in adj[v] for v in adj)
    assert all(u in adj[v] for v in adj for u in adj[v])
    lower = clique_lower_bound(adj)
    upper = greedy_upper(adj)
    tested = []
    chi = None
    for k in range(lower, upper + 1):
        result = colorable(adj, k)
        tested.append((k, result))
        if result:
            chi = k
            break
    assert chi is not None
    assert all(not ok for k, ok in tested if k < chi)
    assert tested[-1] == (chi, True)
    print(name, "vertices", len(adj), "edges", sum(map(len, adj.values())) // 2)
    print(name, "clique_lower_bound", lower)
    print(name, "greedy_upper_bound", upper)
    print(name, "tested_k_colorability", tested)
    print(name, "chromatic_number", chi)
    print(name, "AH.679 PASS")

analyze("transported", data["gt"])
analyze("standard", data["gs"])
print("Scope: exact chromatic numbers of the two finite simple adjacency graphs only.")
