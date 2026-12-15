#!/usr/bin/env python3
"""Exact algebraic checks for the three Reidemeister moves (Stage 511).

The RIII check is the Artin action of B_3 on F_3.  RII is checked by
composing inverse conjugation updates on the under-strand meridian.  RI
is checked by the one-arc Wirtinger relation collapsing to an identity.
This is a local algebraic certificate, not an ambient-isotopy classifier.
"""
from __future__ import annotations

def reduce(word):
    out=[]
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)

def inv(word):
    return tuple(-x for x in reversed(word))

def mul(*words):
    return reduce(x for w in words for x in w)

def subst(word, images):
    out=()
    for letter in word:
        image=images[abs(letter)-1]
        out=mul(out, image if letter>0 else inv(image))
    return out

def compose(f,g):
    """Composition f after g, with maps represented on free generators."""
    return tuple(subst(g[i], f) for i in range(len(f)))

def sigma(i,n=3):
    # Positive Artin generator: x_i -> x_i x_(i+1) x_i^-1,
    # x_(i+1) -> x_i; all other meridians fixed. i is zero-based.
    out=[(k+1,) for k in range(n)]
    a=(i+1,); b=(i+2,)
    out[i]=mul(a,b,inv(a))
    out[i+1]=a
    return tuple(out)

def sigma_inv(i,n=3):
    # Inverse automorphism: x_i -> x_(i+1), x_(i+1) -> x_(i+1)^-1 x_i x_(i+1).
    out=[(k+1,) for k in range(n)]
    a=(i+1,); b=(i+2,)
    out[i]=b
    out[i+1]=mul(inv(b),a,b)
    return tuple(out)

def main():
    # RI: the over- and under-meridian are the same local arc x.
    x=(1,)
    ri_relation=mul(x, x, inv(x), inv(x))
    assert ri_relation==()

    # RII: two consecutive opposite crossings act by sigma followed by
    # its inverse; both strand meridians return exactly to their inputs.
    s=sigma(0,2); si=sigma_inv(0,2)
    assert compose(si,s)==((1,),(2,))
    assert compose(s,si)==((1,),(2,))

    # RIII: the two sides induce the same automorphism of F_3 (Yang-Baxter).
    s1,s2=sigma(0),sigma(1)
    lhs=compose(s1,compose(s2,s1))
    rhs=compose(s2,compose(s1,s2))
    assert lhs==rhs,(lhs,rhs)
    assert all(reduce(w)==w for w in lhs)

    print("RI one-arc Wirtinger relation: PASS")
    print("RII inverse crossing pair cancels on F2: PASS")
    print("RIII Artin action satisfies braid/Yang-Baxter relation on F3: PASS")
    print("Stage 511: PASS")

if __name__=="__main__":
    main()
