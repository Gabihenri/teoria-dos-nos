#!/usr/bin/env python3
"""AH.7.523-C15: exact left/right kernels of the restricted cup evaluation matrices."""
# The kernels are invariants of this finite evaluation matrix, not global H^2 classes.
import importlib.util
from pathlib import Path

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, Path(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

bar = load("ah7516", "verificadores/ah7516_c15_bar_tor_cycles.py")
pair = load("ah7517", "verificadores/ah7517_c15_joint_cup_pairing_rank.py")

EXPECTED_RANK = {"M1": 5, "M2": 2, "M3": 2}
EXPECTED_LEFT_NULLITY = {"M1": 3, "M2": 5, "M3": 5}
EXPECTED_RIGHT_NULLITY = {"M1": 11, "M2": 7, "M3": 7}

def rref_and_pivots(matrix, ncols):
    a = [[x & 1 for x in row] for row in matrix]
    pivots = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(a)) if a[i][c]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        for i in range(len(a)):
            if i != r and a[i][c]:
                a[i] = [x ^ y for x, y in zip(a[i], a[r])]
        pivots.append(c)
        r += 1
        if r == len(a):
            break
    return a[:r], pivots

def nullspace(matrix, ncols):
    rr, pivots = rref_and_pivots(matrix, ncols)
    free = [j for j in range(ncols) if j not in pivots]
    basis = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for i, p in enumerate(pivots):
            v[p] = rr[i][f]
        basis.append(tuple(v))
    return basis, len(pivots)

def build_rows(name, data):
    H, a, chars = data["H"], data["a"], data["chars"]
    pairs = tuple((i, j) for i in range(4) for j in range(i + 1, 4))
    cycles = [pair.comm_cycle(H, a, i, j) for i, j in pairs]
    rels = [bar.relation_chain(H, a, "translation", j) for j in range(4)]
    rels.append(bar.relation_chain(H, a, "square"))
    for coeffs, z in data["torsion"]:
        C = {}
        for j, n in enumerate(coeffs):
            if n:
                bar.chain_add(C, rels[j], n)
        boundary = bar.boundary(H, a, C)
        target = {}
        for j, n in enumerate(z):
            if n:
                target[bar.T(tuple(1 if k == j else 0 for k in range(4)))] = 2*n
        if z[4]:
            target[(bar.ZERO, 1)] = 2*z[4]
        assert boundary == target
        cycles.append(C)
    return [pair.evalrow(C, chars) for C in cycles]

def main():
    for name, data in bar.MODELS.items():
        rows = build_rows(name, data)
        nrows, ncols = len(rows), len(rows[0])
        left_basis, left_rank = nullspace(
            [[rows[i][j] for i in range(nrows)] for j in range(ncols)], nrows
        )
        right_basis, right_rank = nullspace(rows, ncols)
        assert left_rank == right_rank
        assert left_rank == EXPECTED_RANK[name]
        assert len(left_basis) == EXPECTED_LEFT_NULLITY[name]
        assert len(right_basis) == EXPECTED_RIGHT_NULLITY[name]
        print(name, "matrix =", (nrows, ncols), "rank =", left_rank)
        print(name, "left-kernel dimension =", len(left_basis))
        print(name, "right-kernel dimension =", len(right_basis))
        print(name, "left-kernel basis (cycle-coordinate relations) =", left_basis)
        print(name, "right-kernel basis vectors =", right_basis)
        print(name, "right-kernel interpretation: cup combinations vanishing on listed cycles only")

    print("PASS: exact F2 row reduction and both kernels for all three restricted matrices.")
    print("No kernel is identified with global homology/cohomology without a spanning theorem.")

if __name__ == "__main__":
    main()
