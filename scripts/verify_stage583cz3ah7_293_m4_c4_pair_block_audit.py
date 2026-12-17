#!/usr/bin/env python3
"""Exact 4x4 census testing a proposed local C4-pair collision argument."""
from itertools import combinations

def all_nonempty_masks(m):
    return range(1, 1 << m)

def union_mask(family, submask):
    out = 0
    for i, g in enumerate(family):
        if (submask >> i) & 1:
            out |= g
    return out

def connected(family):
    n = len(family)
    seen = {0}
    stack = [0]
    while stack:
        i = stack.pop()
        for j in range(n):
            if j not in seen and family[i] & family[j]:
                seen.add(j)
                stack.append(j)
    return len(seen) == n

def c4_count(family):
    return sum((family[i] & family[j]).bit_count() *
               ((family[i] & family[j]).bit_count() - 1) // 2
               for i, j in combinations(range(len(family)), 2))

def mu(family):
    return len({union_mask(family, s) for s in range(1 << len(family))})

def has_four_distinct_empty_block(family):
    """Some C4 pair A,B has four distinct unions at T=empty."""
    for i, j in combinations(range(len(family)), 2):
        a, b = family[i], family[j]
        if (a & b).bit_count() >= 2:
            if len({0, a, b, a | b}) == 4:
                return True
    return False

def census_m4():
    m = 4
    universe = (1 << m) - 1
    totals = {"covering_connected": 0, "with_c4": 0,
              "c4_with_four_distinct_empty_block": 0}
    maxima = {"all_c4": 0, "four_distinct_empty_block": 0}
    witnesses = {}
    for family in combinations(all_nonempty_masks(m), m):
        if __import__("functools").reduce(int.__or__, family, 0) != universe:
            continue
        if not connected(family):
            continue
        totals["covering_connected"] += 1
        c4 = c4_count(family) > 0
        if not c4:
            continue
        totals["with_c4"] += 1
        value = mu(family)
        maxima["all_c4"] = max(maxima["all_c4"], value)
        if value == maxima["all_c4"]:
            witnesses["all_c4"] = family
        if has_four_distinct_empty_block(family):
            totals["c4_with_four_distinct_empty_block"] += 1
            maxima["four_distinct_empty_block"] = max(
                maxima["four_distinct_empty_block"], value)
            if value == maxima["four_distinct_empty_block"]:
                witnesses["four_distinct_empty_block"] = family
    return totals, maxima, witnesses

def main():
    totals, maxima, witnesses = census_m4()
    assert totals == {
        "covering_connected": 1094,
        "with_c4": 887,
        "c4_with_four_distinct_empty_block": 375,
    }, totals
    assert maxima == {"all_c4": 8, "four_distinct_empty_block": 7}, maxima
    # Concrete connected counterexample to the naive claim that a fixed
    # C4 pair always creates a collision in its four local choices.
    example = (0b0111, 0b1011, 0b1100, 0b1001)
    assert connected(example) and c4_count(example) > 0
    assert len({0, example[0], example[1], example[0] | example[1]}) == 4
    assert mu(example) == 7
    print({"totals": totals, "maxima": maxima,
           "witness_masks": {k: list(v) for k, v in witnesses.items()},
           "local_block_counterexample_masks": list(example),
           "local_block_union_count": 4, "local_block_family_mu": 7})

if __name__ == "__main__":
    main()
