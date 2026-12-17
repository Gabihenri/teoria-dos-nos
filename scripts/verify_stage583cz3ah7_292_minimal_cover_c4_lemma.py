#!/usr/bin/env python3
"""Exhaustive finite audit of the extremal minimal-cover lemma.

For |X|=r and t=r-1, an inclusion-minimal t-generator cover of X
must consist of the r-1 pairs {x,p_i}, where x is the unique
non-private point. Consequently every pair of distinct generators
intersects in exactly {x}; no C4 can occur inside that minimal cover.
"""
from itertools import combinations

def is_minimal_cover(family, universe):
    if set().union(*family) != set(universe):
        return False
    for i in range(len(family)):
        reduced = family[:i] + family[i+1:]
        if set().union(*reduced) == set(universe):
            return False
    return True

def verify_r(r):
    U = tuple(range(r))
    nonempty = [frozenset(s) for k in range(2, r+1)
                for s in combinations(U, k)]
    t = r - 1
    checked = 0
    for fam in combinations(nonempty, t):
        if not is_minimal_cover(fam, U):
            continue
        checked += 1
        # For r=2, the sole generator is X itself (the one-pair edge case).
        if r == 2:
            assert fam[0] == frozenset(U)
            continue
        # For r>=3, each generator has exactly one private point.
        private = []
        for i, B in enumerate(fam):
            others = set().union(*(fam[:i] + fam[i+1:]))
            p = B - others
            assert len(p) == 1, (r, fam, i, p)
            private.append(next(iter(p)))
        assert len(set(private)) == t
        leftover = set(U) - set(private)
        assert len(leftover) == 1
        x = next(iter(leftover))
        for i, B in enumerate(fam):
            assert B == frozenset({x, private[i]}), (r, fam, x, private[i])
        for A, B in combinations(fam, 2):
            assert len(A & B) == 1 and x in A & B
    return checked

def main():
    results = {r: verify_r(r) for r in range(2, 6)}
    # r=2: the sole minimal one-generator cover is X itself,
    # the sole cover is X itself.
    assert results[2] == 1
    print({"universe_sizes": list(results), "minimal_nonunitary_extremal_covers_checked": results,
           "conclusion": "t=r-1 forces a star of pairs; C4 is impossible inside such a cover"})
if __name__ == "__main__":
    main()
