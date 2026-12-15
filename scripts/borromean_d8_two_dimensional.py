#!/usr/bin/env python3
"""Exact D8 quotient, nonabelian H^1 slice, and 2D Fox cohomology."""
from collections import defaultdict
from itertools import product
import sympy as sp


def reduce_word(word):
    out = []
    for ch in word:
        if out and out[-1] == ch.swapcase():
            out.pop()
        else:
            out.append(ch)
    return tuple(out)


def mul_words(*words):
    return reduce_word(tuple(ch for w in words for ch in w))


def inv_word(w):
    return tuple(ch.swapcase() for ch in reversed(w))


def comm(u, v):
    return mul_words(u, v, inv_word(u), inv_word(v))


def fox(w):
    out = {g: defaultdict(int) for g in "abc"}
    for i, ch in enumerate(w):
        suffix = w[i + 1:]
        if ch in "abc":
            out[ch][suffix] += 1
        else:
            out[ch.lower()][mul_words((ch,), suffix)] -= 1
    return {g: {w: n for w, n in terms.items() if n}
            for g, terms in out.items()}


# D8 elements r^i s^j, with (i,j)(k,l)=(i+(-1)^j k,j+l).
D8 = tuple(product(range(4), range(2)))
ONE = (0, 0)


def dmul(x, y):
    i, j = x
    k, ell = y
    return ((i + (-1)**j * k) % 4, (j + ell) % 2)


def dinv(x):
    return next(y for y in D8
                if dmul(x, y) == ONE and dmul(y, x) == ONE)


def conjugate(g, x):
    return dmul(dmul(g, x), dinv(g))


def orbit(pair):
    x, y = pair
    return frozenset((conjugate(g, x), conjugate(g, y)) for g in D8)


def generated_subgroup(x, y):
    generators = (x, y, dinv(x), dinv(y))
    seen, stack = {ONE}, [ONE]
    while stack:
        z = stack.pop()
        for q in generators:
            w = dmul(z, q)
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return seen


def evaluate_word(word, matrices):
    result = sp.eye(next(iter(matrices.values())).rows)
    for ch in word:
        result = result * matrices[ch]
    return result


def evaluate_fox(derivatives, matrices):
    n = next(iter(matrices.values())).rows
    result = {}
    for g, terms in derivatives.items():
        total = sp.zeros(n)
        for word, coefficient in terms.items():
            total += coefficient * evaluate_word(word, matrices)
        result[g] = total
    return result


def cochain_ranks(matrices, dr, ds):
    n = next(iter(matrices.values())).rows
    fr, fs = evaluate_fox(dr, matrices), evaluate_fox(ds, matrices)
    d0 = sp.Matrix.vstack(*(matrices[g].T - sp.eye(n) for g in "abc"))
    d1 = sp.Matrix.vstack(
        sp.Matrix.hstack(*(fr[g].T for g in "abc")),
        sp.Matrix.hstack(*(fs[g].T for g in "abc")),
    )
    assert d1 * d0 == sp.zeros(2*n, n)
    return d0.rank(), d1.rank()


def main():
    a, b, c = ("a",), ("b",), ("c",)
    rword = comm(a, comm(c, ("B",)))
    sword = comm(b, comm(a, ("C",)))
    dr, ds = fox(rword), fox(sword)

    # Exact enumeration of the c=1 slice of Hom(G,D8)/conjugation.
    pairs = tuple(product(D8, repeat=2))
    orbit_representatives = {}
    for pair in pairs:
        orb = orbit(pair)
        orbit_representatives.setdefault(orb, pair)
    generating_pairs = [p for p in pairs
                        if len(generated_subgroup(*p)) == 8]
    generating_orbits = {orbit(p) for p in generating_pairs}
    assert len(pairs) == 64
    assert len(orbit_representatives) == 28
    assert len(generating_pairs) == 24
    assert len(generating_orbits) == 6

    # D8 faithful irreducible standard representation.
    R = sp.Matrix([[0, -1], [1, 0]])
    S = sp.diag(1, -1)
    I = sp.eye(2)
    assert R**4 == I and S**2 == I and S*R*S == R.inv()
    standard = {"a": R, "b": S, "c": I,
                "A": R.inv(), "B": S.inv(), "C": I}

    # Trivial plus the character b -> -1, a,c -> 1.
    split = {"a": I, "b": S, "c": I,
             "A": I, "B": S, "C": I}

    ranks_std = cochain_ranks(standard, dr, ds)
    ranks_split = cochain_ranks(split, dr, ds)
    dims_std = (2-ranks_std[0], 6-sum(ranks_std), 4-ranks_std[1])
    dims_split = (2-ranks_split[0], 6-sum(ranks_split), 4-ranks_split[1])
    assert ranks_std == (2, 2) and dims_std == (0, 2, 2)
    assert ranks_split == (1, 0) and dims_split == (1, 5, 4)

    # Both relators vanish in D8 under a=r, b=s, c=1.
    # The matrix identities above verify the same quotient relation.

    print("D8 group law and standard representation: PASS")
    print("c=1 slice: 64 homomorphisms, 28 conjugacy classes: PASS")
    print("Generating pairs: 24; surjective conjugacy classes: 6: PASS")
    print(f"Standard module ranks={ranks_std}, dimensions(H0,H1,H2)={dims_std}")
    print(f"Split module ranks={ranks_split}, dimensions(H0,H1,H2)={dims_split}")
    print("Fox cochain identity d1*d0=0 for both modules: PASS")


if __name__ == "__main__":
    main()
