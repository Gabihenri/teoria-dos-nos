#!/usr/bin/env python3
"""Exact algebraic checks for the three Reidemeister moves (Stage 511).

RI is checked using the actual one-arc Wirtinger relation
x_out = x_over x_in x_over^{-1}, with all three arc labels identified
for the kink. RII and RIII use the Artin action on free groups.
This is a local algebraic certificate, not an ambient-isotopy classifier.
"""
from __future__ import annotations


def reduce(word):
    out = []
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
    out = ()
    for letter in word:
        image = images[abs(letter) - 1]
        out = mul(out, image if letter > 0 else inv(image))
    return out


def compose(f, g):
    """Composition f after g, with maps represented on free generators."""
    return tuple(subst(g[i], f) for i in range(len(f)))


def sigma(i, n=3):
    out = [(k + 1,) for k in range(n)]
    a = (i + 1,)
    b = (i + 2,)
    out[i] = mul(a, b, inv(a))
    out[i + 1] = a
    return tuple(out)


def sigma_inv(i, n=3):
    out = [(k + 1,) for k in range(n)]
    a = (i + 1,)
    b = (i + 2,)
    out[i] = b
    out[i + 1] = mul(inv(b), a, b)
    return tuple(out)


def main():
    # RI: c = a b a^-1 (or c = a^-1 b a); the kink identifies a=b=c=x.
    x = (1,)
    over = under_in = under_out = x
    positive_rhs = mul(over, under_in, inv(over))
    negative_rhs = mul(inv(over), under_in, over)
    assert positive_rhs == negative_rhs == x
    assert mul(under_out, inv(positive_rhs)) == ()
    assert mul(under_out, inv(negative_rhs)) == ()

    # Record why the old [x,x] test was insufficient as a Wirtinger check.
    former_weak_word = mul(x, x, inv(x), inv(x))
    assert former_weak_word == ()

    s = sigma(0, 2)
    si = sigma_inv(0, 2)
    identity_f2 = ((1,), (2,))
    assert compose(si, s) == identity_f2
    assert compose(s, si) == identity_f2

    s1, s2 = sigma(0), sigma(1)
    lhs = compose(s1, compose(s2, s1))
    rhs = compose(s2, compose(s1, s2))
    assert lhs == rhs, (lhs, rhs)
    assert all(reduce(w) == w for w in lhs)

    print("RI positive and negative one-arc Wirtinger relations: PASS")
    print("RII inverse crossing pair cancels on F2: PASS")
    print("RIII Artin/Yang-Baxter relation on F3: PASS")
    print("Stage 511: PASS")


if __name__ == "__main__":
    main()
