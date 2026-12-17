#!/usr/bin/env python3
"""Exact distribution of union-map fibre profiles for connected 5x5 C4 multisets."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from functools import reduce
from operator import or_

def union_mask(family, subset):
    result = 0
    for i, generator in enumerate(family):
        if subset >> i & 1:
            result |= generator
    return result

def connected(family):
    seen, stack = {0}, [0]
    while stack:
        i = stack.pop()
        for j in range(len(family)):
            if j not in seen and family[i] & family[j]:
                seen.add(j)
                stack.append(j)
    return len(seen) == len(family)

def has_c4(family):
    return any((family[i] & family[j]).bit_count() >= 2
               for i, j in combinations(range(len(family)), 2))

def fibre_profile(family):
    fibres = Counter(union_mask(family, s) for s in range(1 << len(family)))
    singleton = sum(size == 1 for size in fibres.values())
    nontrivial = sum(size >= 2 for size in fibres.values())
    largest = max(fibres.values())
    return len(fibres), singleton, nontrivial, largest

def census():
    totals = Counter()
    mu_histogram = Counter()
    extremal_profiles = Counter()
    extremal_examples = {}
    for family in combinations_with_replacement(range(1, 32), 5):
        if reduce(or_, family, 0) != 31 or not connected(family) or not has_c4(family):
            continue
        totals["families_with_c4"] += 1
        mu, singleton, nontrivial, largest = fibre_profile(family)
        mu_histogram[mu] += 1
        if mu == 16:
            extremal_profiles[(singleton, nontrivial, largest)] += 1
            extremal_examples.setdefault((singleton, nontrivial, largest), family)
    return totals, mu_histogram, extremal_profiles, extremal_examples

def main():
    totals, mu_histogram, profiles, examples = census()
    expected_mu = {
        2: 1, 3: 115, 4: 1740, 5: 9325, 6: 25460,
        7: 42351, 8: 47860, 9: 44850, 10: 34125,
        11: 21935, 12: 11022, 13: 5160, 14: 1740,
        15: 240, 16: 315
    }
    expected_profiles = {
        (15, 1, 17): 65, (14, 2, 9): 140,
        (12, 4, 5): 90, (8, 8, 3): 20
    }
    assert totals["families_with_c4"] == 246239
    assert dict(mu_histogram) == expected_mu
    assert dict(profiles) == expected_profiles
    print({
        "families_with_c4": totals["families_with_c4"],
        "mu_histogram": dict(sorted(mu_histogram.items())),
        "extremal_fibre_profiles": {
            str(k): v for k, v in sorted(profiles.items())
        },
        "representative_masks": {
            str(k): list(v) for k, v in sorted(examples.items())
        }
    })

if __name__ == "__main__":
    main()
