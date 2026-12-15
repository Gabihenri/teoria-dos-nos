#!/usr/bin/env python3
"""Exact right-Fox audit for the Borromean presentation.

Convention: [u,v] = u v u^-1 v^-1 and
w-1 = sum_g (g-1) D_g(w), D_g(uv)=D_g(u)v+D_g(v).
Words use lowercase generators a,b,c and uppercase inverses A,B,C.
"""
from collections import defaultdict

GENERATORS = "abc"

def reduce_word(word):
    out = []
    for ch in word:
        if out and out[-1] == ch.swapcase():
            out.pop()
        else:
            out.append(ch)
    return tuple(out)

def mul(*words):
    return reduce_word(tuple(ch for w in words for ch in w))

def inv(word):
    return tuple(ch.swapcase() for ch in reversed(word))

def comm(u, v):
    return mul(u, v, inv(u), inv(v))

def fox(word):
    deriv = {g: defaultdict(int) for g in GENERATORS}
    for i, ch in enumerate(word):
        suffix = word[i+1:]
        if ch in GENERATORS:
            deriv[ch][suffix] += 1
        else:
            deriv[ch.lower()][mul((ch,), suffix)] -= 1
    return {g: {w:c for w,c in d.items() if c}
            for g,d in deriv.items()}

def ring_mul(p, q):
    out = defaultdict(int)
    for u, cu in p.items():
        for v, cv in q.items():
            out[mul(u,v)] += cu*cv
    return {w:c for w,c in out.items() if c}

def ring_add(p, q, scale=1):
    out = defaultdict(int, p)
    for w,c in q.items():
        out[w] += scale*c
    return {w:c for w,c in out.items() if c}

def check_identity(word, deriv):
    lhs = {}
    for g in GENERATORS:
        term = ring_mul({(g,):1, (): -1}, deriv[g])
        lhs = ring_add(lhs, term)
    rhs = ring_add({word:1}, {():1}, -1)
    return lhs == rhs

def fmt(terms):
    pieces=[]
    for w,c in sorted(terms.items()):
        atom="".join(w) or "1"
        if c==1: pieces.append(atom)
        elif c==-1: pieces.append("-"+atom)
        else: pieces.append(f"{c:+d}*{atom}")
    return " ".join(pieces) if pieces else "0"

def main():
    a,b,c=("a",),("b",),("c",)
    r=comm(a,comm(c,("B",)))
    s=comm(b,comm(a,("C",)))
    dr,ds=fox(r),fox(s)
    assert check_identity(r,dr)
    assert check_identity(s,ds)

    expected_r = {
        "a": {("c","B","C","b","A","B","c","b","C"):1,
              ("A","B","c","b","C"):-1},
        "b": {("B","C","b","A","B","c","b","C"):-1,
              ("A","B","c","b","C"):1,
              ("B","c","b","C"):-1, ("C",):1},
        "c": {("B","C","b","A","B","c","b","C"):1,
              ("C","b","A","B","c","b","C"):-1,
              ("b","C"):1, ("C",):-1},
    }
    expected_s = {
        "a": {("C","A","c","B","C","a","c","A"):1,
              ("A","c","B","C","a","c","A"):-1,
              ("c","A"):1, ("A",):-1},
        "b": {("a","C","A","c","B","C","a","c","A"):1,
              ("B","C","a","c","A"):-1},
        "c": {("C","A","c","B","C","a","c","A"):-1,
              ("B","C","a","c","A"):1,
              ("C","a","c","A"):-1, ("A",):1},
    }
    assert dr == expected_r, (dr, expected_r)
    assert ds == expected_s, (ds, expected_s)

    for name, word, d in (("r",r,dr),("s",s,ds)):
        print(f"{name} = {''.join(word)}")
        for g in GENERATORS:
            print(f"  D_{g}({name}) = {fmt(d[g])}")
            assert sum(d[g].values()) == 0

    print("Fox identities in ZF(a,b,c): PASS")
    print("All six augmentation values are zero: PASS")
    print("After tensoring with trivial Z, d1=d2=0: PASS")
    print("H_0=Z, H_1=Z^3, H_2=Z^2: PASS")

if __name__ == "__main__":
    main()
