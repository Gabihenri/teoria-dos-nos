#!/usr/bin/env python3
"""AH.7.304: exact Hall-slack census via subset zeta transforms (5x5)."""
from collections import Counter
from itertools import combinations, combinations_with_replacement


def connected(generators):
    seen, stack = 1, [0]
    while stack:
        i = stack.pop()
        for j in range(len(generators)):
            if not (seen >> j) & 1 and generators[i] & generators[j]:
                seen |= 1 << j
                stack.append(j)
    return seen == (1 << len(generators)) - 1


def fibres_of(generators):
    fibres = {}
    for subset in range(1 << len(generators)):
        union = 0
        for i, generator in enumerate(generators):
            if subset >> i & 1:
                union |= generator
        fibres.setdefault(union, []).append(subset)
    return fibres


def hall_slacks(fibres):
    """Return exact Hall slacks for all nonempty subsets of double fibres.

    A large fibre Z is adjacent to exactly those double unions Y with Y⊆Z.
    If C_Z is its bitmask of adjacent double vertices, then for A:
      cap(N(A)) = P - sum_{Z: C_Z disjoint A} p_Z.
    The latter sum is a subset-zeta lookup.
    """
    doubles = sorted(y for y, members in fibres.items() if len(members) == 2)
    k = len(doubles)
    if not k:
        return {"D": 0, "P": 0, "minimum_slack": None,
                "minimum_subsets": [], "tight_subset_count": 0,
                "slack_histogram": {}}

    full = (1 << k) - 1
    cap_by_coverage = [0] * (1 << k)
    total_capacity = 0
    for z, members in fibres.items():
        n = len(members)
        if n < 4:
            continue
        p = (n - 1) * (n - 3)
        coverage = 0
        for j, y in enumerate(doubles):
            if y & z == y:
                coverage |= 1 << j
        if coverage:
            cap_by_coverage[coverage] += p
            total_capacity += p

    # zeta[M] = sum(cap_by_coverage[C] for C subseteq M)
    zeta = cap_by_coverage[:]
    for bit in range(k):
        step = 1 << bit
        for mask in range(1 << k):
            if mask & step:
                zeta[mask] += zeta[mask ^ step]

    hist = Counter()
    minimum = None
    minimizers = []
    tight = 0
    for subset in range(1, 1 << k):
        capacity = total_capacity - zeta[full ^ subset]
        slack = capacity - subset.bit_count()
        hist[slack] += 1
        if slack == 0:
            tight += 1
        if minimum is None or slack < minimum:
            minimum = slack
            minimizers = [subset]
        elif slack == minimum:
            minimizers.append(subset)

    return {
        "D": k, "P": total_capacity, "minimum_slack": minimum,
        "minimum_subsets": minimizers, "tight_subset_count": tight,
        "slack_histogram": dict(sorted(hist.items())),
        "double_unions": doubles,
    }


def census_5x5_hall():
    examined = valid = with_doubles = 0
    minimum_slack = None
    witness = None
    slack_histogram = Counter()
    tight_family_count = 0
    families_with_tight_proper_subset = 0
    maximum_D = 0
    for generators in combinations_with_replacement(range(1, 32), 5):
        examined += 1
        union_all = 0
        for g in generators:
            union_all |= g
        if union_all != 31 or not connected(generators):
            continue
        if not any((generators[i] & generators[j]).bit_count() >= 2
                   for i, j in combinations(range(5), 2)):
            continue
        valid += 1
        fibres = fibres_of(generators)
        result = hall_slacks(fibres)
        if not result["D"]:
            continue
        with_doubles += 1
        maximum_D = max(maximum_D, result["D"])
        for slack, count in result["slack_histogram"].items():
            slack_histogram[slack] += count
        if result["tight_subset_count"]:
            tight_family_count += 1
        full = (1 << result["D"]) - 1
        if any(s != full for s in result["minimum_subsets"]) and result["minimum_slack"] == 0:
            families_with_tight_proper_subset += 1
        if minimum_slack is None or result["minimum_slack"] < minimum_slack:
            minimum_slack = result["minimum_slack"]
            witness = {
                "generators": generators, "D": result["D"], "P": result["P"],
                "minimum_slack": result["minimum_slack"],
                "minimum_subsets": result["minimum_subsets"],
                "double_unions": result["double_unions"],
                "fibre_profile": dict(sorted(Counter(map(len, fibres.values())).items())),
            }
    return {
        "multisets_examined": examined,
        "connected_covering_C4": valid,
        "families_with_double_fibres": with_doubles,
        "maximum_D": maximum_D,
        "minimum_Hall_slack": minimum_slack,
        "minimum_slack_witness": witness,
        "families_with_at_least_one_tight_Hall_subset": tight_family_count,
        "families_with_tight_proper_subset_at_minimum": families_with_tight_proper_subset,
        "Hall_slack_histogram_over_all_nonempty_subsets": dict(sorted(slack_histogram.items())),
    }


def main():
    result = census_5x5_hall()
    assert result["multisets_examined"] == 324632
    assert result["connected_covering_C4"] == 246239
    assert result["families_with_double_fibres"] == 167065
    assert result["maximum_D"] == 8
    assert result["minimum_Hall_slack"] == 1
    assert result["families_with_at_least_one_tight_Hall_subset"] == 0
    assert result["families_with_tight_proper_subset_at_minimum"] == 0
    print(result)


if __name__ == "__main__":
    main()
