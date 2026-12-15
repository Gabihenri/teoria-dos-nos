#!/usr/bin/env python3
"""Exact comparison of D8 and Q8 in the c=1 slice and 2D Fox modules."""
from itertools import product
from collections import defaultdict
import sympy as sp


def reduce_word(w):
    out = []
    for ch in w:
        if out and out[-1] == ch.swapcase():
            out.pop()
        else:
            out.append(ch)
    return tuple(out)


def mul_words(*ws):
    return reduce_word(tuple(ch for w in ws for ch in w))


def inv_word(w):
    return tuple(ch.swapcase() for ch in reversed(w))


def comm(u, v):
    return mul_words(u, v, inv_word(u), inv_word(v))


def right_fox(w):
    d = {g: defaultdict(int) for g in "abc"}
    for i, ch in enumerate(w):
        suffix = w[i + 1:]
        if ch in "abc":
            d[ch][suffix] += 1
        else:
            d[ch.lower()][mul_words((ch,), suffix)] -= 1
    return {g: {w: n for w, n in terms.items() if n}
            for g, terms in d.items()}


def evaluate_word(word, matrices):
    out = sp.eye(next(iter(matrices.values())).rows)
    for ch in word:
        out = out * matrices[ch]
    return out


def evaluate_fox(derivatives, matrices):
    n = next(iter(matrices.values())).rows
    return {
        g: sum((coef * evaluate_word(w, matrices)
                for w, coef in terms.items()), sp.zeros(n))
        for g, terms in derivatives.items()
    }


def cohomology_data(matrices, dr, ds):
    n = next(iter(matrices.values())).rows
    fr, fs = evaluate_fox(dr, matrices), evaluate_fox(ds, matrices)
    d0 = sp.Matrix.vstack(*(matrices[g].T - sp.eye(n) for g in "abc"))
    d1 = sp.Matrix.vstack(
        sp.Matrix.hstack(*(fr[g].T for g in "abc")),
        sp.Matrix.hstack(*(fs[g].T for g in "abc")),
    )
    assert d1 * d0 == sp.zeros(2*n, n)
    r0, r1 = d0.rank(), d1.rank()
    return r0, r1, (n-r0, 3*n-r0-r1, 2*n-r1)


# D8 = <r,s | r^4=s^2=1, srs=r^-1>, order eight.
D8 = tuple(product(range(4), range(2)))
D8_ONE = (0, 0)


def d8_mul(x, y):
    i, j = x
    k, ell = y
    return ((i + (-1)**j * k) % 4, (j + ell) % 2)


def d8_inv(x):
    return next(y for y in D8
                if d8_mul(x, y) == D8_ONE and d8_mul(y, x) == D8_ONE)


def d8_conj(g, x):
    return d8_mul(d8_mul(g, x), d8_inv(g))


# Q8 = {+/-1,+/-i,+/-j,+/-k}; multiplication table for basis units.
Q8 = tuple((sgn, unit) for unit in ("1", "i", "j", "k")
           for sgn in (1, -1))
Q8_ONE = (1, "1")
_QTAB = {
    ("1", "1"): (1, "1"), ("1", "i"): (1, "i"),
    ("1", "j"): (1, "j"), ("1", "k"): (1, "k"),
    ("i", "1"): (1, "i"), ("j", "1"): (1, "j"),
    ("k", "1"): (1, "k"),
    ("i", "i"): (-1, "1"), ("j", "j"): (-1, "1"),
    ("k", "k"): (-1, "1"),
    ("i", "j"): (1, "k"), ("j", "i"): (-1, "k"),
    ("j", "k"): (1, "i"), ("k", "j"): (-1, "i"),
    ("k", "i"): (1, "j"), ("i", "k"): (-1, "j"),
}


def q8_mul(x, y):
    sign, unit = _QTAB[(x[1], y[1])]
    return (x[0] * y[0] * sign, unit)


def q8_inv(x):
    return next(y for y in Q8
                if q8_mul(x, y) == Q8_ONE and q8_mul(y, x) == Q8_ONE)


def q8_conj(g, x):
    return q8_mul(q8_mul(g, x), q8_inv(g))


def conjugacy_orbit(pair, group, conjugate):
    return frozenset((conjugate(g, pair[0]), conjugate(g, pair[1]))
                     for g in group)


def generated_size(x, y, one, group_inv, group_mul):
    seen, stack = {one}, [one]
    gens = (x, y, group_inv(x), group_inv(y))
    while stack:
        z = stack.pop()
        for g in gens:
            w = group_mul(z, g)
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen)


def count_slice(group, one, group_mul, group_inv, conjugate):
    pairs = tuple(product(group, repeat=2))
    orbits = {conjugacy_orbit(p, group, conjugate) for p in pairs}
    generating = [p for p in pairs
                  if generated_size(*p, one, group_inv, group_mul) == len(group)]
    generating_orbits = {
        conjugacy_orbit(p, group, conjugate) for p in generating
    }
    return len(pairs), len(orbits), len(generating), len(generating_orbits)


def main():
    a, b, c = ("a",), ("b",), ("c",)
    rel1 = comm(a, comm(c, ("B",)))
    rel2 = comm(b, comm(a, ("C",)))
    dr, ds = right_fox(rel1), right_fox(rel2)

    d8_counts = count_slice(D8, D8_ONE, d8_mul, d8_inv, d8_conj)
    q8_counts = count_slice(Q8, Q8_ONE, q8_mul, q8_inv, q8_conj)
    assert d8_counts == (64, 28, 24, 6)
    assert q8_counts == (64, 28, 24, 6)

    # Faithful irreducible complex 2D representation of Q8:
    # i -> diag(i,-i), j -> [[0,1],[-1,0]], k=ij.
    I = sp.eye(2)
    A = sp.diag(sp.I, -sp.I)
    B = sp.Matrix([[0, 1], [-1, 0]])
    q8_module = {
        "a": A, "b": B, "c": I,
        "A": A.inv(), "B": B.inv(), "C": I,
    }
    assert A**2 == -I and B**2 == -I
    assert A*B == -B*A
    assert evaluate_word(rel1, q8_module) == I
    assert evaluate_word(rel2, q8_module) == I
    q8_data = cohomology_data(q8_module, dr, ds)
    assert q8_data == (2, 2, (0, 2, 2))

    # D8 faithful standard module (real matrices, viewed over C).
    R = sp.Matrix([[0, -1], [1, 0]])
    S = sp.diag(1, -1)
    d8_module = {
        "a": R, "b": S, "c": I,
        "A": R.inv(), "B": S.inv(), "C": I,
    }
    d8_data = cohomology_data(d8_module, dr, ds)
    assert d8_data == (2, 2, (0, 2, 2))

    # S3 standard irreducible module, same convention as Etapa 222.
    X = sp.Matrix([[0, 1], [1, 0]])
    Y = sp.Matrix([[1, -1], [0, -1]])
    s3_module = {
        "a": X, "b": Y, "c": I,
        "A": X.inv(), "B": Y.inv(), "C": I,
    }
    s3_data = cohomology_data(s3_module, dr, ds)
    assert s3_data == (2, 2, (0, 2, 2))

    print("D8 c=1 slice: 64 maps, 28 conjugacy classes, 24 surjections, 6 surjection classes: PASS")
    print("Q8 c=1 slice: 64 maps, 28 conjugacy classes, 24 surjections, 6 surjection classes: PASS")
    print(f"D8 standard module: ranks={d8_data[:2]}, H={d8_data[2]}")
    print(f"Q8 faithful complex 2D module: ranks={q8_data[:2]}, H={q8_data[2]}")
    print(f"S3 standard module: ranks={s3_data[:2]}, H={s3_data[2]}")
    print("Fox cochain identities and exact Gaussian-rational ranks: PASS")


if __name__ == "__main__":
    main()
