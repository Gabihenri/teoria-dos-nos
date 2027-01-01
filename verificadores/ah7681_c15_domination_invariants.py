#!/usr/bin/env python3
"""AH.7.681-C15: exact domination number and minimum dominating sets."""
from pathlib import Path
from itertools import combinations
import runpy

ROOT = Path(__file__).resolve().parents[1]
data = runpy.run_path(str(ROOT / "verificadores/ah7676_c15_independent_cramer_adjacency_audit.py"))

def components(adj):
    unseen = set(adj)
    out = []
    while unseen:
        root = min(unseen, key=repr)
        unseen.remove(root)
        stack = [root]
        comp = set()
        while stack:
            v = stack.pop()
            comp.add(v)
            for u in adj[v] & unseen:
                unseen.remove(u)
                stack.append(u)
        out.append(comp)
    return out

def solve_component(adj, comp):
    vertices = sorted(comp, key=repr)
    index = {v:i for i,v in enumerate(vertices)}
    closed = []
    for v in vertices:
        mask = 1 << index[v]
        for u in adj[v]:
            if u in index:
                mask |= 1 << index[u]
        closed.append(mask)
    full = (1 << len(vertices)) - 1
    # Enumerate subsets by cardinality. First feasible layer is gamma;
    # every subset in that layer is counted exactly once.
    for k in range(1, len(vertices) + 1):
        witnesses = []
        for chosen in combinations(range(len(vertices)), k):
            covered = 0
            for i in chosen:
                covered |= closed[i]
            if covered == full:
                witnesses.append(chosen)
        if witnesses:
            return k, len(witnesses), tuple(vertices[i] for i in witnesses[0]), k
    raise AssertionError("Every finite graph has a dominating set.")

def analyze(name, adj):
    comps = components(adj)
    gamma_total = 0
    count_total = 1
    profiles = []
    witness = set()
    for comp in comps:
        gamma, count, chosen, layer = solve_component(adj, comp)
        gamma_total += gamma
        count_total *= count
        witness.update(chosen)
        profiles.append((len(comp), gamma, count, layer))
    assert len(witness) == gamma_total
    for v in adj:
        assert v in witness or bool(adj[v] & witness)
    print(name, "vertices", len(adj), "edges", sum(map(len, adj.values())) // 2)
    print(name, "component_profile_(size,gamma,count,search_layer)", profiles)
    print(name, "domination_number", gamma_total)
    print(name, "number_of_minimum_dominating_sets", count_total)
    print(name, "witness_size", len(witness))
    print(name, "AH.681 PASS")

analyze("transported", data["gt"])
analyze("standard", data["gs"])
print("Scope: exact domination invariants of the two finite simple adjacency graphs only.")
