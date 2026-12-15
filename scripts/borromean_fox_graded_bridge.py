#!/usr/bin/env python3
"""Exact right-Fox/Magnus audit for the Borromean two-relator presentation.

Convention: [u,v] = u v u^-1 v^-1.
Words are tuples over a,b,c,A,B,C, with uppercase inverse letters.
All group-word and truncated noncommutative polynomial arithmetic is integral.
"""

from collections import defaultdict

GENS = ("a", "b", "c")


def reduce_word(word):
    out = []
    for ch in word:
        if out and out[-1].swapcase() == ch:
            out.pop()
        else:
            out.append(ch)
    return tuple(out)


def inv_word(word):
    return tuple(ch.swapcase() for ch in reversed(word))


def mul_word(u, v):
    return reduce_word(tuple(u) + tuple(v))


def comm(u, v):
    return mul_word(mul_word(mul_word(u, v), inv_word(u)), inv_word(v))


def right_fox(word):
    """D_i with w-1 = sum_i (g_i-1) D_i(w)."""
    deriv = {g: defaultdict(int) for g in GENS}
    for i, ch in enumerate(word):
        suffix = word[i + 1 :]
        if ch in GENS:
            deriv[ch][suffix] += 1
        else:
            g = ch.lower()
            deriv[g][mul_word((ch,), suffix)] -= 1
    return deriv


def gr_add(p, q, scale=1):
    out = defaultdict(int, p)
    for w, c in q.items():
        out[w] += scale * c
    return {w: c for w, c in out.items() if c}


def gr_mul(p, q):
    out = defaultdict(int)
    for u, cu in p.items():
        for v, cv in q.items():
            out[mul_word(u, v)] += cu * cv
    return {w: c for w, c in out.items() if c}


def gr_word(w):
    return {tuple(w): 1}


def check_fox_identity(word):
    deriv = right_fox(word)
    lhs = {}
    for g in GENS:
        term = gr_mul(
            gr_add(gr_word((g,)), gr_word(()), -1),
            dict(deriv[g]),
        )
        lhs = gr_add(lhs, term)
    rhs = gr_add(gr_word(word), gr_word(()), -1)
    return lhs == rhs


def poly_mul(p, q, maxdeg):
    out = defaultdict(int)
    for u, cu in p.items():
        for v, cv in q.items():
            if len(u) + len(v) <= maxdeg:
                out[u + v] += cu * cv
    return {w: c for w, c in out.items() if c}


def magnus_letter(ch, maxdeg):
    g = ch.lower()
    if ch.islower():
        return {(): 1, (g,): 1}
    out = {(): 1}
    for k in range(1, maxdeg + 1):
        out[(g,) * k] = (-1) ** k
    return out


def magnus_word(word, maxdeg):
    p = {(): 1}
    for ch in word:
        p = poly_mul(p, magnus_letter(ch, maxdeg), maxdeg)
    return p


def fox_magnus_degree_two(word):
    deriv = right_fox(word)
    out = {}
    for g in GENS:
        total = defaultdict(int)
        for suffix, coeff in deriv[g].items():
            for mon, value in magnus_word(suffix, 2).items():
                total[mon] += coeff * value
        out[g] = {m: c for m, c in total.items() if c and len(m) == 2}
    return out


def pretty(poly):
    if not poly:
        return "0"
    names = {("b", "c"): "YZ", ("c", "b"): "ZY",
             ("c", "a"): "ZX", ("a", "c"): "XZ",
             ("b", "a"): "YX", ("a", "b"): "XY"}
    terms = []
    for mon, coeff in sorted(poly.items()):
        atom = names.get(mon, "".join(mon).upper())
        terms.append((f"+{atom}" if coeff == 1 else
                      f"-{atom}" if coeff == -1 else
                      f"{coeff:+d}{atom}"))
    result = " ".join(terms)
    return result[1:] if result.startswith("+") else result


def main():
    a, b, c = ("a",), ("b",), ("c",)
    r = comm(a, comm(c, ("B",)))
    s = comm(b, comm(a, ("C",)))

    assert check_fox_identity(r)
    assert check_fox_identity(s)

    r2 = fox_magnus_degree_two(r)
    s2 = fox_magnus_degree_two(s)

    expected_r = {
        "a": {("b", "c"): 1, ("c", "b"): -1},
        "b": {("c", "a"): -1},
        "c": {("b", "a"): 1},
    }
    expected_s = {
        "a": {("c", "b"): 1},
        "b": {("c", "a"): 1, ("a", "c"): -1},
        "c": {("a", "b"): -1},
    }
    assert r2 == expected_r, (r2, expected_r)
    assert s2 == expected_s, (s2, expected_s)

    print("Right Fox identity for r: PASS")
    print("Right Fox identity for s: PASS")
    print("Magnus degree-2 symbols:")
    for name, data in (("r", r2), ("s", s2)):
        print(f"  {name}:")
        for g in GENS:
            print(f"    D_{g} = {pretty(data[g])}")
    print("Match with Etapa 216 d2(f1), d2(f2): PASS")


if __name__ == "__main__":
    main()
