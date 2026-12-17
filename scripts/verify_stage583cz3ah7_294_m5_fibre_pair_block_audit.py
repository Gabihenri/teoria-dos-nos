#!/usr/bin/env python3
"""Exact 5x5 multiset census and C4 pair-block/fibre audit."""
from itertools import combinations_with_replacement, combinations
from collections import Counter
from functools import reduce
from operator import or_

def union_mask(family, submask):
    out = 0
    for i, g in enumerate(family):
        if (submask >> i) & 1:
            out |= g
    return out

def mu(family):
    return len({union_mask(family, s) for s in range(1 << len(family))})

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

def c4_pairs(family):
    return [(i, j) for i, j in combinations(range(len(family)), 2)
            if (family[i] & family[j]).bit_count() >= 2]

def local_collision_count(family, i, j):
    rest = [k for k in range(len(family)) if k not in (i, j)]
    count = 0
    for s in range(1 << len(rest)):
        base = 0
        for q, k in enumerate(rest):
            if (s >> q) & 1:
                base |= family[k]
        images = {base, base | family[i], base | family[j],
                  base | family[i] | family[j]}
        if len(images) < 4:
            count += 1
    return count

def census():
    m = 5
    universe = (1 << m) - 1
    totals = Counter()
    max_mu = -1
    max_count = 0
    max_witness = None
    min_block_hist = Counter()
    zero_block_distinct_witness = None
    zero_block_repeated_witness = None
    max_mu_fibre = None

    for family in combinations_with_replacement(range(1, 1 << m), m):
        if reduce(or_, family, 0) != universe or not connected(family):
            continue
        totals["connected_cover"] += 1
        pairs = c4_pairs(family)
        if not pairs:
            continue
        totals["with_c4"] += 1
        value = mu(family)
        if value > max_mu:
            max_mu, max_count, max_witness = value, 1, family
        elif value == max_mu:
            max_count += 1
        if value == max_mu and max_mu_fibre is None:
            max_mu_fibre = family

        best_local = min(local_collision_count(family, i, j)
                         for i, j in pairs)
        min_block_hist[best_local] += 1
        if best_local == 0:
            if len(set(family)) == len(family):
                if zero_block_distinct_witness is None:
                    zero_block_distinct_witness = family
            elif zero_block_repeated_witness is None:
                zero_block_repeated_witness = family

    return (totals, max_mu, max_count, max_witness,
            min_block_hist, zero_block_distinct_witness,
            zero_block_repeated_witness, max_mu_fibre)

def main():
    (totals, maximum, maximum_count, witness, hist,
     distinct_witness, repeated_witness, _) = census()
    assert totals == Counter({"connected_cover": 254596, "with_c4": 246239})
    assert maximum == 16 and maximum_count == 315
    assert hist == Counter({
        0: 7380, 2: 1440, 3: 2400, 4: 44160,
        5: 8160, 6: 79765, 7: 33968, 8: 68966
    })
    assert distinct_witness == (1, 2, 3, 7, 27)
    assert repeated_witness == (1, 1, 1, 7, 27)
    assert mu(distinct_witness) == 7
    assert mu(repeated_witness) == 5
    print({
        "totals": dict(totals),
        "maximum_mu_among_C4": maximum,
        "number_of_maximizers": maximum_count,
        "minimum_local_collision_count_histogram": dict(sorted(hist.items())),
        "distinct_generators_zero_local_collision_witness": list(distinct_witness),
        "distinct_witness_mu": mu(distinct_witness),
        "repeated_generators_zero_local_collision_witness": list(repeated_witness),
        "repeated_witness_mu": mu(repeated_witness)
    })

if __name__ == "__main__":
    main()
