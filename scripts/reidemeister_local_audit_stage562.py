#!/usr/bin/env python3
"""Stage 562: independent audit of local Reidemeister certificates."""
from reidemeister_stage511 import compose, inv, mul, reduce, sigma, sigma_inv


def verify_ri():
    x = (1,)
    # Wirtinger convention c = a b a^-1; for a kink a=b=c=x.
    relator = mul(x, inv(mul(x, x, inv(x))))
    assert relator == ()
    # Opposite convention also reduces after the same arc identification.
    relator_opposite = mul(x, inv(mul(inv(x), x, x)))
    assert relator_opposite == ()
    # Negative control: a generic relation with distinct labels is not
    # automatically the identity, so the checker is not vacuous.
    generic = mul((2,), inv(mul(x, x, inv(x))))
    assert generic != ()
    print("RI: one-arc Wirtinger relation reduces to identity: PASS")
    print("RI: distinct-arc negative control remains nontrivial: PASS")


def verify_rii():
    s, si = sigma(0, 2), sigma_inv(0, 2)
    identity = ((1,), (2,))
    assert compose(si, s) == identity
    assert compose(s, si) == identity
    print("RII: both inverse crossing orders act identically on F2: PASS")


def verify_riii():
    s1, s2 = sigma(0), sigma(1)
    lhs = compose(s1, compose(s2, s1))
    rhs = compose(s2, compose(s1, s2))
    assert lhs == rhs
    assert all(reduce(word) == word for word in lhs)
    print("RIII: Artin/Yang-Baxter relation holds on F3: PASS")


def main():
    verify_ri()
    verify_rii()
    verify_riii()
    print("Stage 562: PASS")


if __name__ == "__main__":
    main()
