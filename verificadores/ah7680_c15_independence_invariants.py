#!/usr/bin/env python3
"""AH.7.680-C15: exact independence number and number of maximum independent sets."""
from pathlib import Path
from functools import lru_cache
import runpy

ROOT = Path(__file__).resolve().parents[1]
data = runpy.run_path(str(ROOT / "verificadores/ah7676_c15_independent_cramer_adjacency_audit.py"))

def components(adj):
    unseen = set(adj)
    out = []
    while unseen:
        root = min(unseen, key=repr)
        stack = [root]
        comp = set()
        unseen.remove(root)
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
    n = len(vertices)
    index = {v:i for i,v in enumerate(vertices)}
    masks = []
    for v in vertices:
        m = 0
        for u in adj[v]:
            if u in index:
                m |= 1 << index[u]
        masks.append(m)

    @lru_cache(None)
    def solve(mask):
        if mask == 0:
            return (0, 1, 0)  # alpha, number of optima, one witness mask
        candidates = [i for i in range(n) if mask >> i & 1]
        v = max(candidates, key=lambda i: ((masks[i] & mask).bit_count(), -i))
        without_v = mask & ~(1 << v)
        a0, c0, w0 = solve(without_v)
        a1, c1, w1 = solve(without_v & ~masks[v])
        a1 += 1
        w1 |= 1 << v
        if a0 > a1:
            return a0, c0, w0
        if a1 > a0:
            return a1, c1, w1
        return a0, c0 + c1, min(w0, w1)

    alpha, count, witness_mask = solve((1 << n) - 1)
    witness = {vertices[i] for i in range(n) if witness_mask >> i & 1}
    assert len(witness) == alpha
    assert all(not (adj[v] & witness) for v in witness)
    return alpha, count, witness, solve.cache_info().currsize

def analyze(name, adj):
    comps = components(adj)
    alpha_total, count_total = 0, 1
    witness = set()
    details = []
    for comp in comps:
        alpha, count, chosen, states = solve_component(adj, comp)
        alpha_total += alpha
        count_total *= count
        witness |= chosen
        details.append((len(comp), alpha, count, states))
    assert len(witness) == alpha_total
    assert all(not (adj[v] & witness) for v in witness)
    assert count_total >= 1
    print(name, "vertices", len(adj), "edges", sum(map(len, adj.values())) // 2)
    print(name, "component_profile_(size,alpha,count,dp_states)", details)
    print(name, "independence_number", alpha_total)
    print(name, "number_of_maximum_independent_sets", count_total)
    print(name, "witness_size", len(witness))
    print(name, "AH.680 PASS")

analyze("transported", data["gt"])
analyze("standard", data["gs"])
print("Scope: exact independent-set invariants of the two finite simple adjacency graphs only.")
