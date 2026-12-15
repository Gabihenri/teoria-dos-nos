#!/usr/bin/env python3
"""Exact-rational audit of 1,944 explicit degree-nine Lie leaders.

This verifies only the candidate subspace, not completeness in the full
bilateral Magnus ideal.
"""
from collections import defaultdict
from fractions import Fraction

ABC = (1, 2, 3)
DEGREE = 9


def add(a, b):
    out = defaultdict(int)
    for w, c in a.items(): out[w] += c
    for w, c in b.items(): out[w] += c
    return {w: c for w, c in out.items() if c}


def scale(a, k):
    return {w: k*c for w, c in a.items() if k*c}


def mul(a, b):
    out = defaultdict(int)
    for u, cu in a.items():
        for v, cv in b.items():
            if len(u) + len(v) <= DEGREE: out[u+v] += cu*cv
    return {w: c for w, c in out.items() if c}


def bracket(a, b):
    return add(mul(a, b), scale(mul(b, a), -1))


def exact_rank(columns):
    pivots = {}
    for column in columns:
        v = {i: Fraction(c) for i, c in column.items() if c}
        while v:
            pivot = min(v)
            if pivot not in pivots:
                divisor = v[pivot]
                pivots[pivot] = {i: z/divisor for i, z in v.items() if z}
                break
            factor = v[pivot]
            for i, z in pivots[pivot].items():
                value = v.get(i, Fraction(0)) - factor*z
                if value: v[i] = value
                else: v.pop(i, None)
    return len(pivots)


def modular_rank(columns, prime):
    pivots = {}
    for column in columns:
        v = {i: c % prime for i, c in column.items() if c % prime}
        while v:
            pivot = min(v)
            if pivot not in pivots:
                inv = pow(v[pivot], -1, prime)
                pivots[pivot] = {i: (z*inv) % prime for i, z in v.items()}
                break
            factor = v[pivot]
            for i, z in pivots[pivot].items():
                value = (v.get(i, 0) - factor*z) % prime
                if value: v[i] = value
                else: v.pop(i, None)
    return len(pivots)


def build_candidates():
    x = {i: {(i,): 1} for i in ABC}
    r1 = bracket(x[1], bracket(x[2], x[3]))
    r2 = bracket(x[2], bracket(x[3], x[1]))
    degree_two = [bracket(x[1], x[2]), bracket(x[1], x[3]),
                  bracket(x[2], x[3])]
    degree_three = [bracket(x[j], r) for j in ABC for r in (r1, r2)]
    degree_five = [bracket(a, r) for a in degree_two for r in (r1, r2)]
    degree_five += [bracket(x[k], s) for k in ABC for s in degree_three]
    degree_six = [bracket(x[k], p) for k in ABC for p in degree_five]
    degree_seven = [bracket(x[k], p) for k in ABC for p in degree_six]
    degree_eight = [bracket(x[k], p) for k in ABC for p in degree_seven]
    degree_nine = [bracket(x[k], p) for k in ABC for p in degree_eight]
    assert len(degree_nine) == 1944
    return [{w: c for w, c in p.items() if len(w) == DEGREE and c}
            for p in degree_nine]


def main():
    columns = build_candidates()
    primes = (1_000_003, 1_000_033, 1_000_037)
    q_rank = exact_rank(columns)
    modular = {p: modular_rank(columns, p) for p in primes}
    assert q_rank == 1244
    assert all(r == q_rank for r in modular.values())
    print("Explicit degree-nine candidates:", len(columns))
    print("Exact rank over Q:", q_rank)
    for p, r in modular.items(): print(f"Rank modulo {p}: {r}")
    print("Verified: 1244-dimensional explicit subspace.")
    print("Not verified: exhaustion of the full Lie intersection.")


if __name__ == "__main__":
    main()
