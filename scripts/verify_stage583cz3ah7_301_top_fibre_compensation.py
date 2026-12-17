#!/usr/bin/env python3
"""AH.7.301: exact 5x5 audit of C4-internal double fibres and top-fibre compensation."""

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement


def connected(generators):
    seen = 1
    stack = [0]
    while stack:
        i = stack.pop()
        for j in range(len(generators)):
            if not (seen >> j) & 1 and generators[i] & generators[j]:
                seen |= 1 << j
                stack.append(j)
    return seen == (1 << len(generators)) - 1


def fibre_map(generators):
    m = len(generators)
    fibres = defaultdict(list)
    for subset in range(1 << m):
        union = 0
        for i, generator in enumerate(generators):
            if subset & (1 << i):
                union |= generator
        fibres[union].append(subset)
    return fibres


def internal_c4_double_fibres(generators, fibres):
    c4_pairs = [
        (i, j)
        for i, j in combinations(range(len(generators)), 2)
        if (generators[i] & generators[j]).bit_count() >= 2
    ]
    count = 0
    for members in fibres.values():
        if len(members) != 2:
            continue
        a, b = members
        if a & b == a:
            lower, upper = a, b
        elif a & b == b:
            lower, upper = b, a
        else:
            continue
        if (upper ^ lower).bit_count() != 1:
            continue
        if any((lower >> i) & 1 and (lower >> j) & 1 for i, j in c4_pairs):
            count += 1
    return count


def census_5x5():
    m = 5
    full = (1 << m) - 1
    candidates = connected_covering_c4 = 0
    families_with_internal = incidences = 0
    top_size_histogram = Counter()
    joint_histogram = Counter()
    minimum_top_size = None
    maximum_internal_doubles = 0
    minimum_top_energy_minus_internal = None
    minimum_witness = None

    # Generator permutations do not change fibre multiplicities, connectivity,
    # covering, or the existence of a C4. Enumerate each multiset once.
    for generators in combinations_with_replacement(range(1, full + 1), m):
        candidates += 1
        union_all = 0
        for generator in generators:
            union_all |= generator
        if union_all != full or not connected(generators):
            continue

        c4_present = any(
            (generators[i] & generators[j]).bit_count() >= 2
            for i, j in combinations(range(m), 2)
        )
        if not c4_present:
            continue
        connected_covering_c4 += 1

        fibres = fibre_map(generators)
        internal_count = internal_c4_double_fibres(generators, fibres)
        if not internal_count:
            continue

        top_size = len(fibres[full])
        top_energy = (top_size - 1) * (top_size - 3) if top_size >= 4 else 0
        assert top_size >= 6
        families_with_internal += 1
        incidences += internal_count
        top_size_histogram[top_size] += 1
        joint_histogram[(top_size, internal_count, top_energy - internal_count)] += 1
        minimum_top_size = top_size if minimum_top_size is None else min(minimum_top_size, top_size)
        maximum_internal_doubles = max(maximum_internal_doubles, internal_count)

        slack = top_energy - internal_count
        if minimum_top_energy_minus_internal is None or slack < minimum_top_energy_minus_internal:
            minimum_top_energy_minus_internal = slack
            minimum_witness = {
                "generator_masks": generators,
                "top_fibre_size": top_size,
                "internal_C4_double_fibres": internal_count,
                "top_fibre_energy": top_energy,
                "energy_minus_internal_count": slack,
            }

    return {
        "multisets_examined": candidates,
        "connected_covering_C4_multisets": connected_covering_c4,
        "families_with_C4_internal_to_a_double_fibre_cover": families_with_internal,
        "internal_C4_double_fibre_incidences": incidences,
        "top_fibre_size_histogram": dict(sorted(top_size_histogram.items())),
        "minimum_top_fibre_size": minimum_top_size,
        "maximum_internal_C4_double_fibres_in_one_family": maximum_internal_doubles,
        "minimum_top_energy_minus_internal_count": minimum_top_energy_minus_internal,
        "minimum_witness": minimum_witness,
        "joint_histogram": [
            {
                "top_fibre_size": n,
                "internal_double_fibres": d,
                "top_energy_minus_d": slack,
                "families": count,
            }
            for (n, d, slack), count in sorted(joint_histogram.items())
        ],
    }


def main():
    result = census_5x5()
    assert result["multisets_examined"] == 324632
    assert result["connected_covering_C4_multisets"] == 246239
    assert result["families_with_C4_internal_to_a_double_fibre_cover"] == 11085
    assert result["internal_C4_double_fibre_incidences"] == 12150
    assert result["minimum_top_fibre_size"] == 6
    assert result["maximum_internal_C4_double_fibres_in_one_family"] == 4
    assert result["minimum_top_energy_minus_internal_count"] == 14
    assert result["top_fibre_size_histogram"] == {
        6: 810, 10: 2520, 12: 1800, 14: 375, 15: 450, 16: 1480,
        17: 290, 18: 1500, 19: 480, 20: 720, 21: 270, 22: 150,
        23: 150, 24: 90,
    }
    print(result)


if __name__ == "__main__":
    main()
