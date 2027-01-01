#!/usr/bin/env python3
"""AH.7.581-C15: exact vertices of the invariant toric hyperplane arrangement."""
from fractions import Fraction
from itertools import combinations, product

MODELS = {
    "M1": {"H": ((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)), "a": (0,0,1,0)},
    "M2": {"H": ((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)), "a": (0,1,0,0)},
    "M3": {"H": ((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)), "a": (0,1,0,0)},
}

def canonical(n):
    n = tuple(n)
    neg = tuple(-x for x in n)
    return min(n, neg)

def solve4(A, b):
    M = [[Fraction(v) for v in A[i]] + [Fraction(b[i])] for i in range(4)]
    for j in range(4):
        pivot = next((i for i in range(j, 4) if M[i][j]), None)
        if pivot is None:
            return None
        M[j], M[pivot] = M[pivot], M[j]
        q = M[j][j]
        M[j] = [v / q for v in M[j]]
        for i in range(4):
            if i == j:
                continue
            q = M[i][j]
            M[i] = [M[i][k] - q * M[j][k] for k in range(5)]
    return tuple(M[i][4] for i in range(4))

def mod1(q):
    return q - (q.numerator // q.denominator)

def arrangement_vertices(H):
    normals = set()
    for j in range(4):
        normals.add(canonical(tuple(int(i == j) for i in range(4))))
    for row in H:
        normals.add(canonical(row))
    families = []
    for n in sorted(normals):
        s = sum(abs(v) for v in n)
        families.append((n, range(-2*s, 2*s + 1)))
    vertices = set()
    # Every arrangement vertex has four linearly independent active normals.
    for selected in combinations(families, 4):
        A = [item[0] for item in selected]
        for ks in product(*(item[1] for item in selected)):
            x = solve4(A, [Fraction(k, 2) for k in ks])
            if x is not None and all(Fraction(0) <= v < Fraction(1) for v in x):
                vertices.add(x)
    return vertices, len(normals)

def affine_map(H, a, x):
    return tuple(mod1(sum(H[i][j] * x[j] for j in range(4)) + Fraction(a[i], 2))
                 for i in range(4))

def main():
    expected = {"M1": 192, "M2": 96, "M3": 128}
    for name, d in MODELS.items():
        H, a = d["H"], d["a"]
        vertices, directions = arrangement_vertices(H)
        images = {affine_map(H, a, x) for x in vertices}
        assert images == vertices, (name, len(vertices), len(images),
                                    len(images - vertices), len(vertices - images))
        assert len(vertices) == expected[name], (name, len(vertices))
        print(f"{name}: {directions} unoriented directions; "
              f"{len(vertices)} exact rational torus vertices; f permutes vertices.")
    print("PASS: exact vertex enumeration and affine invariance for M1-M3.")
    print("The result is the 0-skeleton only; edge/face/cell incidences remain open.")
    print("No chain complex or H3 computation is claimed.")

if __name__ == "__main__":
    main()
