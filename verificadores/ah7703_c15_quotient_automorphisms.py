#!/usr/bin/env python3
"""AH.7.703-C15: automorphisms and orbits of the twin-class quotient."""
import itertools
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
runpy.run_path(str(ROOT / "verificadores/ah7702_c15_twin_quotient.py"))

# Quotient reconstructed from the exact class-neighborhood result of AH.702.
S = ["S0", "S1", "S2"]
C = ["C0", "C1", "C2"]
adj = {
    "C0": {"S0", "S1", "S2"},
    "C1": {"S1", "S2"},
    "C2": {"S0", "S2"},
    "S0": {"C0", "C2"},
    "S1": {"C0", "C1"},
    "S2": {"C0", "C1", "C2"},
}
V = S + C
E = {frozenset((u, v)) for u in V for v in adj[u] if u.startswith("C")}
autos = []
for ps in itertools.permutations(S):
    smap = dict(zip(S, ps))
    for pc in itertools.permutations(C):
        cmap = dict(zip(C, pc))
        m = {**smap, **cmap}
        image = {frozenset((m[u], m[v])) for edge in E for u, v in [tuple(edge)]}
        if image == E:
            autos.append(m)
assert len(autos) == 2, len(autos)

def orbit(items):
    remaining = set(items)
    out = []
    while remaining:
        x = min(remaining)
        o = {a[x] for a in autos}
        out.append(o)
        remaining -= o
    return sorted((sorted(o) for o in out), key=lambda x: (len(x), x))

vertex_orbits = orbit(V)
edge_orbits = []
remaining = set(E)
while remaining:
    e = min(remaining, key=lambda z: sorted(z))
    o = {frozenset((a[next(iter(e))], a[next(iter(e - {next(iter(e))}))])) for a in autos}
    # Normalize by mapping each endpoint under every automorphism.
    o = {frozenset(a[v] for v in e) for a in autos}
    edge_orbits.append(o)
    remaining -= o
edge_orbits = sorted((sorted(tuple(sorted(e)) for e in o) for o in edge_orbits), key=lambda x: (len(x), x))
print("automorphism_count", len(autos))
print("vertex_orbits", vertex_orbits)
print("edge_orbits", edge_orbits)
assert vertex_orbits == [["C0"], ["S2"], ["C1", "C2"], ["S0", "S1"]]
assert sorted(len(o) for o in edge_orbits) == [1,2,2,2]
print("AH.703 PASS: the bipartition-preserving automorphism group has order 2 and four vertex orbits.")
print("Scope: automorphisms of the finite labeled quotient graph only; no topological conclusion.")
