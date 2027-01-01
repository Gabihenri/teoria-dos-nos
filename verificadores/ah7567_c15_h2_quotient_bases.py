#!/usr/bin/env python3
"""AH.7.567-C15: explicit F2 equations and quotient bases for H^2 central C2 extensions."""
import importlib.util
from itertools import product
from pathlib import Path

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, Path(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

audit = load("ah7531", "verificadores/ah7531_c15_full_class2_relation_audit.py")
uct = load("ah7473", "verificadores/ah7473_c15_bockstein_mod2_dimensions.py")
base = audit.base
N = 11


def rref_f2(rows, n=N):
    A = [[x & 1 for x in row] for row in rows]
    pivots = []
    r = 0
    for j in range(n):
        pivot = next((i for i in range(r, len(A)) if A[i][j]), None)
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        for i in range(len(A)):
            if i != r and A[i][j]:
                A[i] = [x ^ y for x, y in zip(A[i], A[r])]
        pivots.append(j)
        r += 1
    return A[:r], pivots


def rank_f2(rows):
    return len(rref_f2(rows)[1])


def independent_basis(vectors):
    out = []
    for v in vectors:
        if rank_f2(out + [v]) > len(out):
            out.append(tuple(x & 1 for x in v))
    return out


def nullspace_f2(rows):
    rr, pivots = rref_f2(rows)
    free = [j for j in range(N) if j not in pivots]
    basis = []
    for f in free:
        v = [0] * N
        v[f] = 1
        for i, p in enumerate(pivots):
            v[p] = rr[i][f]
        basis.append(tuple(v))
    return basis


def dot_f2(x, y):
    return sum(a * b for a, b in zip(x, y)) % 2


def gauge_generators(H, a):
    out = []
    for k in range(4):
        u = tuple(int(i == k) for i in range(4))
        db = tuple((u[j] + sum(H[i][j] * u[i] for i in range(4))) % 2
                   for j in range(4))
        dq = sum(a[i] * u[i] for i in range(4)) % 2
        out.append((0,) * 6 + db + (dq,))
    return independent_basis(out)


def extend_basis(start, target):
    out = list(start)
    added = []
    for v in target:
        if rank_f2(out + [v]) > len(out):
            out.append(v)
            added.append(v)
    return added


EXPECTED = {
    "M1": {
        "constraints": [(0,1,0,0,0,0,0,0,0,0,0),
                        (0,0,0,1,0,0,0,0,0,0,0),
                        (0,0,0,0,0,1,0,0,0,0,0),
                        (0,0,0,0,0,0,0,0,1,0,0)],
        "gauge": [(0,0,0,0,0,0,0,0,0,0,1)],
        "quotient": [(0,0,0,0,0,0,0,0,0,1,0),
                     (0,0,0,0,0,0,0,1,0,0,0),
                     (0,0,0,0,0,0,1,0,0,0,0),
                     (0,0,0,0,1,0,0,0,0,0,0),
                     (0,0,1,0,0,0,0,0,0,0,0),
                     (1,0,0,0,0,0,0,0,0,0,0)],
        "valid_dim": 7, "h2_dim": 6,
    },
    "M2": {
        "constraints": [(0,0,0,1,0,0,0,0,0,0,0),
                        (0,0,0,0,1,0,0,0,0,0,0),
                        (0,0,0,0,0,1,0,0,0,0,0),
                        (0,0,0,0,0,0,0,1,0,0,0),
                        (1,1,0,0,0,0,0,0,1,0,0)],
        "gauge": [(0,0,0,0,0,0,0,0,0,0,1),
                  (0,0,0,0,0,0,1,0,0,0,0)],
        "quotient": [(0,0,0,0,0,0,0,0,0,1,0),
                     (0,0,1,0,0,0,0,0,0,0,0),
                     (0,1,0,0,0,0,0,0,1,0,0),
                     (1,0,0,0,0,0,0,0,1,0,0)],
        "valid_dim": 6, "h2_dim": 4,
    },
    "M3": {
        "constraints": [(0,0,0,1,0,0,0,0,0,0,0),
                        (1,0,0,0,1,0,0,0,0,0,0),
                        (0,1,0,0,0,1,0,0,0,0,0),
                        (0,0,0,0,0,0,0,1,0,0,0),
                        (1,1,0,0,0,0,0,0,1,0,0)],
        "gauge": [(0,0,0,0,0,0,0,0,0,0,1),
                  (0,0,0,0,0,0,1,0,0,1,0)],
        "quotient": [(0,0,0,0,0,0,0,0,0,1,0),
                     (0,0,1,0,0,0,0,0,0,0,0),
                     (0,1,0,0,0,1,0,0,1,0,0),
                     (1,0,0,0,1,0,0,0,1,0,0)],
        "valid_dim": 6, "h2_dim": 4,
    },
}


def main():
    all_params = list(product((0, 1), repeat=N))
    for name, model in base.MODELS.items():
        H, a = model["H"], model["a"]
        valid = {p for p in all_params if audit.valid(H, a, p)}
        valid_basis = independent_basis(sorted(valid))
        constraints = nullspace_f2(valid_basis)
        exp = EXPECTED[name]
        assert len(valid_basis) == exp["valid_dim"]
        assert set(constraints) == set(exp["constraints"])
        # The equations characterize the exact valid set, not merely its span.
        predicted = {p for p in all_params if all(dot_f2(row, p) == 0 for row in constraints)}
        assert predicted == valid

        gauge = gauge_generators(H, a)
        assert gauge == exp["gauge"]
        assert all(v in valid for v in gauge)
        quotient = extend_basis(gauge, valid_basis)
        assert quotient == exp["quotient"]
        assert len(quotient) == exp["h2_dim"]
        assert rank_f2(gauge + quotient) == exp["valid_dim"]

        h2_dim = 2 + 2 * uct.DATA[name]["T_rank"]
        assert h2_dim == exp["h2_dim"]
        print(f"{name}: valid-space dimension={len(valid_basis)}, "
              f"gauge rank={len(gauge)}, quotient/H2 dimension={len(quotient)}")
        print(f"{name}: exact linear constraints={constraints}")
        print(f"{name}: quotient basis representatives={quotient}")

    print("PASS: exact linear equations, gauge subspaces, and explicit H^2 quotient bases.")
    print("Basis order: c01,c02,c03,c12,c13,c23,b0,b1,b2,b3,q.")
    print("Scope: central extensions by C2 with trivial action, as classified in AH.566.")


if __name__ == "__main__":
    main()
