#!/usr/bin/env python3
"""AH.7.650-C15: exact cube symmetries of the common rank-four vertex gap data."""
from itertools import permutations, product
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7640_c15_compare_rank4_vertices.py"))
models = base["models"]
mv, Pinv, PTinv = base["mv"], base["Pinv"], base["PTinv"]
P = base["P"]
clipped_planes, canon, vertex_data = base["clipped_planes"], base["canon"], base["vertex_data"]
H2, H3 = models["M2"][0], models["M3"][0]
axes = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
trans_normals = tuple(mv(PTinv, n) for n in axes + tuple(tuple(r) for r in H2))
std_normals = axes + tuple(tuple(r) for r in H3)
boundary = {canon(tuple(2*x for x in row), k) for row in Pinv for k in (0, 2)}
transported = clipped_planes(trans_normals) | boundary
standard = clipped_planes(std_normals) | boundary
vt, mt = vertex_data(transported)
vs, ms = vertex_data(standard)
common = vt & vs
delta = {x: mt[x] - ms[x] for x in common}

def matvec(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(4)) for i in range(4))

def cube_image(x, perm, flips):
    z = mv(Pinv, x)
    zp = tuple((1 - z[perm[i]]) if flips[i] else z[perm[i]] for i in range(4))
    return matvec(P, zp)

set_stabilizers = []
gap_stabilizers = []
for perm in permutations(range(4)):
    for flips in product((0, 1), repeat=4):
        image = {cube_image(x, perm, flips) for x in common}
        if image == common:
            set_stabilizers.append((perm, flips))
            if all(delta[cube_image(x, perm, flips)] == delta[x] for x in common):
                gap_stabilizers.append((perm, flips))

print("Cube isometries tested:", 24 * 16)
print("Common vertices:", len(common))
print("Setwise stabilizers of common vertex set:", len(set_stabilizers))
print("Setwise stabilizers preserving signed gap pointwise:", len(gap_stabilizers))
print("Setwise-only, not gap-preserving:", len(set_stabilizers) - len(gap_stabilizers))
print("Gap-preserving transformations (perm, flips):")
for perm, flips in gap_stabilizers:
    print(perm, flips)
assert len(common) == 67
assert len(set_stabilizers) >= 1
assert len(gap_stabilizers) <= len(set_stabilizers)
print("PASS: exact enumeration of all 384 hypercube isometries.")
print("Scope: symmetry of the finite common rank-four vertex set and its signed-gap labeling only; no global topological conclusion.")
