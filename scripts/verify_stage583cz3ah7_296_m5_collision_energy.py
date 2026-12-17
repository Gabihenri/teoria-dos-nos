#!/usr/bin/env python3
"""Exact 5x5 collision-energy census for union-map fibres."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from functools import reduce
from operator import or_

def union_mask(family, subset):
    value = 0
    for i, generator in enumerate(family):
        if subset >> i & 1:
            value |= generator
    return value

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

def fibre_statistics(family):
    fibres = Counter(union_mask(family, s) for s in range(1 << len(family)))
    mu = len(fibres)
    deficit = (1 << len(family)) - mu
    collision_energy = sum(size * (size - 1) // 2 for size in fibres.values())
    largest = max(fibres.values())
    return mu, deficit, collision_energy, largest

def census():
    totals = 0
    by_mu = defaultdict(lambda: [0, 10**9, -1])
    joint = Counter()
    equality = 0
    violations = []
    global_min = (10**9, None)
    for family in combinations_with_replacement(range(1, 32), 5):
        if reduce(or_, family, 0) != 31 or not connected(family) or not has_c4(family):
            continue
        totals += 1
        mu, deficit, energy, largest = fibre_statistics(family)
        joint[(mu, energy)] += 1
        row = by_mu[mu]
        row[0] += 1
        row[1] = min(row[1], energy)
        row[2] = max(row[2], energy)
        if 2 * energy == 3 * deficit:
            equality += 1
        if 2 * energy < 3 * deficit:
            violations.append((family, mu, deficit, energy))
        if energy < global_min[0]:
            global_min = (energy, family)
    return totals, by_mu, joint, equality, violations, global_min

def main():
    totals, by_mu, joint, equality, violations, global_min = census()
    expected = {
        2: (1, 465, 465), 3: (115, 225, 435),
        4: (1740, 169, 406), 5: (9325, 105, 378),
        6: (25460, 93, 351), 7: (42351, 77, 325),
        8: (47860, 61, 300), 9: (44850, 45, 276),
        10: (34125, 42, 253), 11: (21935, 39, 231),
        12: (11022, 36, 210), 13: (5160, 31, 155),
        14: (1740, 46, 154), 15: (240, 59, 98),
        16: (315, 24, 136)
    }
    assert totals == 246239
    assert {mu: tuple(row) for mu, row in by_mu.items()} == expected
    assert equality == 20
    assert not violations
    assert global_min[0] == 24
    assert sum(joint.values()) == totals
    print({
        "families_with_C4": totals,
        "by_mu_count_min_energy_max_energy": dict(sorted(
            (mu, tuple(row)) for mu, row in by_mu.items())),
        "collision_energy_ge_3_over_2_deficit": True,
        "equality_families": equality,
        "violations": len(violations),
        "global_minimum_energy": global_min[0],
        "global_minimum_witness_masks": list(global_min[1]),
        "distinct_mu_energy_pairs": len(joint)
    })

if __name__ == "__main__":
    main()
