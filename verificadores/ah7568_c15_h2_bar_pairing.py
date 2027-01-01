#!/usr/bin/env python3
"""AH.7.568-C15: pair the explicit H2 extension basis with global bar cycles."""
import importlib.util
from itertools import combinations
from pathlib import Path


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, Path(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


audit = load("ah7531", "verificadores/ah7531_c15_full_class2_relation_audit.py")
bar = load("ah7516", "verificadores/ah7516_c15_bar_tor_cycles.py")
base = audit.base

# AH.567 basis order: c01,c02,c03,c12,c13,c23,b0,b1,b2,b3,q.
def basis_params(name):
    def v(**kw):
        keys = ("c01","c02","c03","c12","c13","c23","b0","b1","b2","b3","q")
        return tuple(kw.get(k, 0) for k in keys)
    if name == "M1":
        return (v(b3=1), v(b1=1), v(b0=1), v(c13=1), v(c03=1), v(c01=1))
    if name == "M2":
        return (v(b3=1), v(c03=1), v(c02=1,b2=1), v(c01=1,b2=1))
    return (v(b3=1), v(c03=1), v(c02=1,c23=1,b2=1), v(c01=1,c13=1,b2=1))


def extension_cocycle(H, a, params, g, h):
    c, b, q = params[:6], params[6:10], params[10]
    v, e = g
    w, d = h
    left = (v, 0)
    right = (w, 0)
    acted = audit.phi(right, H, b, c) if e else right
    product = audit.mul(left, acted, c)
    if e and d:
        product = audit.mul(product, (a, q), c)
    gh = bar.mul(H, a, g, h)
    assert product[0] == gh[0] and gh[1] == (e + d) % 2
    return product[1] % 2


def commutator_cycle(H, a, i, j):
    ei = tuple(int(k == i) for k in range(4))
    ej = tuple(int(k == j) for k in range(4))
    ti, tj = bar.T(ei), bar.T(ej)
    C = bar.word_chain(H, a, (ti, tj, bar.T(bar.negv(ei)), bar.T(bar.negv(ej))))
    bar.chain_add(C, {(ti, bar.T(bar.negv(ei))): 1}, -1)
    bar.chain_add(C, {(tj, bar.T(bar.negv(ej))): 1}, -1)
    assert bar.boundary(H, a, C) == {}
    return C


def mixed_invariant_cycle(H, a, u):
    assert bar.mv(H, u) == u
    s, t = (bar.ZERO, 1), bar.T(u)
    assert bar.mul(H, a, s, t) == bar.mul(H, a, t, s)
    C = {(s, t): 1, (t, s): -1}
    assert bar.boundary(H, a, C) == {}
    return C


INVARIANT_BASES = {
    "M1": ((0,0,1,0), (0,0,0,1)),
    "M2": ((0,1,0,0), (0,0,1,0)),
    "M3": ((0,1,0,0), (0,0,1,0)),
}
EXPECTED_CUP = {
    "M1": (1,1,0,0,0,0),
    "M2": (0,0,0,0),
    "M3": (0,0,0,0),
}
EXPECTED_SQ1 = {
    "M1": ((0,0,1,0,0,0), (0,1,0,0,0,0)),
    "M2": ((1,0,0,0),),
    "M3": ((1,0,0,0),),
}
EXPECTED_TOR_CUP = {"M1": (0,1), "M2": (0,), "M3": (0,)}


def rank_f2(rows):
    A = [[x & 1 for x in row] for row in rows]
    if not A:
        return 0
    r = 0
    for j in range(len(A[0])):
        p = next((i for i in range(r, len(A)) if A[i][j]), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        for i in range(len(A)):
            if i != r and A[i][j]:
                A[i] = [x ^ y for x, y in zip(A[i], A[r])]
        r += 1
        if r == len(A):
            break
    return r


def solve_unique(A, y):
    m, n = len(A), len(A[0])
    M = [[x & 1 for x in A[i]] + [y[i] & 1] for i in range(m)]
    pivots, r = [], 0
    for j in range(n):
        p = next((i for i in range(r, m) if M[i][j]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(m):
            if i != r and M[i][j]:
                M[i] = [x ^ z for x, z in zip(M[i], M[r])]
        pivots.append(j)
        r += 1
    for i in range(r, m):
        assert M[i][:n] == [0] * n
        assert M[i][n] == 0, ("cochain class outside extension-basis span", y)
    assert len(pivots) == n, "extension classes are not independent on the chosen cycles"
    x = [0] * n
    for i, j in enumerate(pivots):
        x[j] = M[i][n]
    return tuple(x)


def cup_value(C, alpha, beta):
    return sum(coef * bar.chi(alpha, g) * bar.chi(beta, h)
               for (g, h), coef in C.items()) % 2


def beta1_value(H, a, alpha, g, h):
    gh = bar.mul(H, a, g, h)
    numerator = bar.chi(alpha, g) + bar.chi(alpha, h) - bar.chi(alpha, gh)
    assert numerator % 2 == 0
    return (numerator // 2) % 2


def main():
    for name, data in bar.MODELS.items():
        H, a = data["H"], data["a"]
        params = basis_params(name)
        assert len(params) == (6 if name == "M1" else 4)
        for p in params:
            assert audit.valid(H, a, p), (name, p, "invalid extension tuple")

        cycles = [commutator_cycle(H, a, i, j)
                  for i, j in combinations(range(4), 2)]
        rels = [bar.relation_chain(H, a, "translation", j) for j in range(4)]
        rels.append(bar.relation_chain(H, a, "square"))
        torsion_cycles = []
        for coeffs, z in data["torsion"]:
            C = {}
            for j, n in enumerate(coeffs):
                if n:
                    bar.chain_add(C, rels[j], n)
            boundary = bar.boundary(H, a, C)
            assert all(v % 2 == 0 for v in boundary.values())
            torsion_cycles.append(C)
            cycles.append(C)
        for u in INVARIANT_BASES[name]:
            cycles.append(mixed_invariant_cycle(H, a, u))

        # The extension factor is a global normalized 2-cocycle by the
        # associative factor-system construction of AH.539/AH.566.
        # This deterministic triple audit checks its implementation.
        samples = [bar.ID]
        for i in range(4):
            for n in (-1, 1):
                v = tuple(n if j == i else 0 for j in range(4))
                samples.extend((bar.T(v), (v, 1)))
        samples.extend([((1,1,0,0),0), ((0,1,1,0),1), ((1,0,0,1),1)])
        for p in params:
            cache = {}
            def F(g, h):
                if (g, h) not in cache:
                    cache[(g, h)] = extension_cocycle(H, a, p, g, h)
                return cache[(g, h)]
            for g in samples:
                for h in samples:
                    for k in samples:
                        gh, hk = bar.mul(H, a, g, h), bar.mul(H, a, h, k)
                        assert (F(h,k) - F(gh,k) + F(g,hk) - F(g,h)) % 2 == 0

        pairing = [
            [sum(coef * extension_cocycle(H, a, p, g, h)
                 for (g, h), coef in C.items()) % 2 for p in params]
            for C in cycles
        ]
        expected_dim = 6 if name == "M1" else 4
        assert rank_f2(pairing) == expected_dim
        print(f"{name}: bar cycles={len(cycles)}, dim H2(F2)={expected_dim}, "
              f"extension/bar pairing rank={rank_f2(pairing)}")

        chars = data["chars"]
        cup_coords = {}
        for i, alpha in enumerate(chars):
            for j, beta in enumerate(chars):
                y = [cup_value(C, alpha, beta) for C in cycles]
                cup_coords[(i,j)] = solve_unique(pairing, y)
        for i in range(len(chars)):
            for j in range(len(chars)):
                assert cup_coords[(i,j)] == cup_coords[(j,i)]
        assert cup_coords[(0,1)] == EXPECTED_CUP[name]
        assert cup_coords[(0,0)] == (0,) * expected_dim
        assert cup_coords[(1,1)] == (0,) * expected_dim

        sq1 = []
        for i, alpha in enumerate(chars):
            y_beta = [
                sum(coef * beta1_value(H, a, alpha, g, h)
                    for (g, h), coef in C.items()) % 2 for C in cycles
            ]
            coord_beta = solve_unique(pairing, y_beta)
            assert coord_beta == cup_coords[(i,i)]
            if i >= 2:
                sq1.append(coord_beta)
        assert tuple(sq1) == EXPECTED_SQ1[name]
        assert rank_f2(sq1) == (2 if name == "M1" else 1)

        torsion_values = tuple(cup_value(C, chars[0], chars[1])
                               for C in torsion_cycles)
        assert torsion_values == EXPECTED_TOR_CUP[name]
        print(f"{name}: x1 cup x2 coordinates in AH.567 basis={cup_coords[(0,1)]}")
        print(f"{name}: Sq1/square classes from non-integral H1 generators={tuple(sq1)}")
        print(f"{name}: evaluations on UCT-Tor cycles={torsion_values}")

    print("PASS: AH.567 extension bases pair perfectly with the augmented global bar-cycle families.")
    print("The cycles span H2(-;F2), since the pairing with a basis of H2(-;F2) has full rank.")
    print("The integral cup product reduces to [b3]+[b1] in M1 and to zero in M2/M3.")
    print("Sq1 of the extra H1(F2) generators gives the reductions of the torsion H2 classes.")
    print("Scope: mod-2 cohomology and the H1 x H1 product; no Whitehead conclusion.")


if __name__ == "__main__":
    main()
