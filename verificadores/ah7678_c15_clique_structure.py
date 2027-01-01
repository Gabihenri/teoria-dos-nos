#!/usr/bin/env python3
"""AH.7.678-C15: clique structure of the certified finite adjacency graphs."""
from collections import Counter
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
data = runpy.run_path(str(ROOT / "verificadores/ah7676_c15_independent_cramer_adjacency_audit.py"))

def maximal_cliques(adj):
    found = []
    def bronk(R, P, X):
        if not P and not X:
            found.append(frozenset(R))
            return
        union = P | X
        pivot = max(union, key=lambda u: len(P & adj[u])) if union else None
        candidates = P - (adj[pivot] if pivot is not None else set())
        for v in list(candidates):
            bronk(R | {v}, P & adj[v], X & adj[v])
            P.remove(v)
            X.add(v)
    bronk(set(), set(adj), set())
    return found

def analyze(name, adj):
    cliques = maximal_cliques(adj)
    sizes = Counter(map(len, cliques))
    maximum = max(sizes, default=0)
    maximum_cliques = [c for c in cliques if len(c) == maximum]
    # Every isolated vertex is a maximal singleton clique; keep it in the census.
    assert sum(sizes.values()) == len(cliques)
    assert all(all(v in adj[u] for u in c for v in c if u != v) for c in cliques)
    assert all(not any(all(v in adj[u] for u in c) for v in set(adj) - set(c)) for c in cliques)
    print(name, "maximal_clique_count", len(cliques))
    print(name, "maximal_clique_size_histogram", dict(sorted(sizes.items())))
    print(name, "clique_number", maximum)
    print(name, "maximum_clique_count", len(maximum_cliques))
    print(name, "maximum_clique_degree_profiles",
          sorted(tuple(sorted(len(adj[v]) for v in c)) for c in maximum_cliques))
    print(name, "AH.678 PASS")

analyze("transported", data["gt"])
analyze("standard", data["gs"])
print("Scope: clique invariants of finite simple adjacency graphs only.")
