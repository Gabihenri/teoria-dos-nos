#!/usr/bin/env python3
"""Rebuild the 36 edge orbits of the Borromean knot-strand cusp link.

The side label w means the side opposite local corner w in T_(t,v).
Global corner classes are listed in increasing w order with w != v.
"""
from collections import defaultdict

V = {
(0,1):(0,1,2),(0,2):(0,3,4),(0,3):(5,6,7),
(1,1):(0,2,4),(1,2):(5,6,3),(1,3):(5,7,1),
(2,1):(5,1,8),(2,2):(5,3,7),(2,3):(0,9,4),
(3,1):(0,4,1),(3,2):(5,7,8),(3,3):(0,3,9),
(4,1):(10,4,2),(4,2):(10,7,1),(4,3):(11,6,3),
(5,1):(10,2,1),(5,2):(11,6,7),(5,3):(11,3,4),
(6,1):(11,4,9),(6,2):(11,7,3),(6,3):(10,8,1),
(7,1):(10,1,4),(7,2):(11,3,9),(7,3):(10,7,8),
}
# For each triangle: (side w, neighbor triangle, neighbor side).
A = {
(0,1):((0,(5,1),0),(2,(1,1),3),(3,(3,1),2)),
(0,2):((0,(5,3),0),(1,(1,1),2),(3,(3,3),2)),
(0,3):((0,(5,2),0),(1,(1,3),2),(2,(1,2),3)),
(1,1):((0,(4,1),0),(2,(0,2),1),(3,(0,1),2)),
(1,2):((0,(4,3),0),(1,(2,2),3),(3,(0,3),2)),
(1,3):((0,(4,2),0),(1,(2,1),3),(2,(0,3),1)),
(2,1):((0,(6,3),0),(2,(3,2),1),(3,(1,3),1)),
(2,2):((0,(6,2),0),(1,(3,2),3),(3,(1,2),1)),
(2,3):((0,(6,1),0),(1,(3,1),3),(2,(3,3),1)),
(3,1):((0,(7,1),0),(2,(0,1),3),(3,(2,3),1)),
(3,2):((0,(7,3),0),(1,(2,1),2),(3,(2,2),1)),
(3,3):((0,(7,2),0),(1,(2,3),2),(2,(0,2),3)),
(4,1):((0,(1,1),0),(2,(5,1),3),(3,(7,1),2)),
(4,2):((0,(1,3),0),(1,(5,1),2),(3,(7,3),2)),
(4,3):((0,(1,2),0),(1,(5,3),2),(2,(5,2),3)),
(5,1):((0,(0,1),0),(2,(4,2),1),(3,(4,1),2)),
(5,2):((0,(0,3),0),(1,(6,2),3),(3,(4,3),2)),
(5,3):((0,(0,2),0),(1,(6,1),3),(2,(4,3),1)),
(6,1):((0,(2,3),0),(2,(7,2),1),(3,(5,3),1)),
(6,2):((0,(2,2),0),(1,(7,2),3),(3,(5,2),1)),
(6,3):((0,(2,1),0),(1,(7,1),3),(2,(7,3),1)),
(7,1):((0,(3,1),0),(2,(4,1),3),(3,(6,3),1)),
(7,2):((0,(3,3),0),(1,(6,1),2),(3,(6,2),1)),
(7,3):((0,(3,2),0),(1,(6,3),2),(2,(4,2),3)),
}

def labels(tv):
    return tuple(w for w in range(4) if w != tv[1])

def ends(side):
    tv, w = side
    return tuple(sorted(V[tv][i] for i, local_w in enumerate(labels(tv))
                        if local_w != w))

parent = {}
def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

def union(x, y):
    x, y = find(x), find(y)
    if x != y:
        parent[y] = x

sides = [(tv, w) for tv in sorted(V) for w in labels(tv)]
parent.update({s:s for s in sides})
for tv, pairings in A.items():
    for w, neighbor, nw in pairings:
        union((tv,w), (neighbor,nw))

classes = defaultdict(list)
for side in sides:
    classes[find(side)].append(side)
orbits = sorted((tuple(sorted(g)) for g in classes.values()), key=lambda g:g[0])
assert len(sides) == 72 and len(orbits) == 36
assert all(len(g) == 2 and ends(g[0]) == ends(g[1]) for g in orbits)

eid = {side:f"e{i:02d}" for i,g in enumerate(orbits,1) for side in g}

def make_chain(sides_in_path, directions):
    out = defaultdict(int)
    for side, (start, finish) in zip(sides_in_path, directions):
        lo, hi = ends(side)
        assert {start, finish} == {lo, hi}
        out[eid[side]] += 1 if (start,finish) == (lo,hi) else -1
    return {k:v for k,v in sorted(out.items()) if v}

mu = make_chain([((3,1),3),((1,1),2)], [(0,4),(4,0)])
lam = make_chain([((3,1),2),((2,1),3),((2,2),3),((3,3),2)],
                 [(0,1),(1,5),(5,3),(3,0)])
assert mu == {"e05":-1,"e20":1}
assert lam == {"e03":1,"e06":-1,"e12":-1,"e14":1}

def boundary(chain):
    result = defaultdict(int)
    for edge, coeff in chain.items():
        orbit = orbits[int(edge[1:])-1]
        lo, hi = ends(orbit[0])
        result[lo] -= coeff
        result[hi] += coeff
    return {v:c for v,c in sorted(result.items()) if c}

assert boundary(mu) == {} and boundary(lam) == {}
print(f"72 side occurrences -> {len(orbits)} edge orbits; all pairings reciprocal.")
print("mu_s =", mu, "; boundary =", boundary(mu))
print("lambda_s =", lam, "; boundary =", boundary(lam))
for i, orbit in enumerate(orbits,1):
    print(f"e{i:02d}: {orbit}; endpoints={ends(orbit[0])}")

# ---- Integral 1-cocycles dual to the peripheral cycles -----------------
# Face orientation signs are propagated so adjacent oriented triangles
# induce opposite orientations on their common edge.
def face_edge_dir(tv, w):
    local = labels(tv)
    k = local.index(w)
    ordered = list(V[tv])
    remaining = [ordered[i] for i in range(3) if i != k]
    direction = 1 if remaining[0] < remaining[1] else -1
    return ((-1) ** k) * direction

face_sign = {}
for root in sorted(V):
    if root in face_sign:
        continue
    face_sign[root] = 1
    stack = [root]
    while stack:
        face = stack.pop()
        for w, neighbor, nw in A[face]:
            relation = -face_edge_dir(face, w) * face_edge_dir(neighbor, nw)
            required = face_sign[face] * relation
            if neighbor in face_sign:
                assert face_sign[neighbor] == required
            else:
                face_sign[neighbor] = required
                stack.append(neighbor)

# Values are listed in edge order e01,...,e36, evaluated on the
# canonical orientation from the lower to the higher global vertex.
u_mu = [0] * 36
for i in (1,2,4,5,8,9,11,13,27,29):
    u_mu[i-1] = -1
u_lambda = [0] * 36
for i, value in {2:1,3:1,10:-1,22:-1,26:1}.items():
    u_lambda[i-1] = value

# Verify the cocycle equation on every oriented triangle:
# sum of cochain values on its oriented boundary is zero.
def face_coboundary(tv, cochain):
    total = 0
    for w in labels(tv):
        side = (tv, w)
        total += face_sign[tv] * face_edge_dir(tv, w) * cochain[int(eid[side][1:]) - 1]
    return total

assert all(face_coboundary(tv, u_mu) == 0 for tv in V)
assert all(face_coboundary(tv, u_lambda) == 0 for tv in V)

def evaluate(cochain, chain):
    return sum(cochain[int(edge[1:])-1] * coeff
               for edge, coeff in chain.items())

assert evaluate(u_mu, mu) == 1
assert evaluate(u_mu, lam) == 0
assert evaluate(u_lambda, mu) == 0
assert evaluate(u_lambda, lam) == 1

print("u_mu nonzero:", [(f"e{i+1:02}",x) for i,x in enumerate(u_mu) if x])
print("u_lambda nonzero:", [(f"e{i+1:02}",x) for i,x in enumerate(u_lambda) if x])
print("period matrix on (mu_s, lambda_s): [[1,0],[0,1]]")
