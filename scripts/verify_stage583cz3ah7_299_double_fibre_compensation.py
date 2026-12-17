#!/usr/bin/env python3
"""Exact audit of double fibres and compensating large fibres in 4x4."""

from collections import Counter, defaultdict
from itertools import combinations, product
from functools import reduce
from operator import or_


def fibre_map(generators):
    fibres = defaultdict(list)
    for subset in range(1 << len(generators)):
        union = 0
        for i, generator in enumerate(generators):
            if subset & (1 << i):
                union |= generator
        fibres[union].append(subset)
    return fibres


def connected(generators):
    m = len(generators)
    if not m:
        return True
    seen, stack = {0}, [0]
    while stack:
        i = stack.pop()
        for j in range(m):
            if j not in seen and generators[i] & generators[j]:
                seen.add(j)
                stack.append(j)
    return len(seen) == m


def has_c4(generators):
    return any(
        (generators[i] & generators[j]).bit_count() >= 2
        for i, j in combinations(range(len(generators)), 2)
    )


def double_fibre_certificate(generators, fibre):
    """Return (S, i) when fibre is exactly {S, S union {i}}."""
    if len(fibre) != 2:
        return None
    a, b = fibre
    if a & b == a:
        lower, upper = a, b
    elif a & b == b:
        lower, upper = b, a
    else:
        return None
    difference = upper ^ lower
    if difference.bit_count() != 1:
        return None
    i = difference.bit_length() - 1
    return lower, i


def census_4x4():
    m = 4
    full = (1 << m) - 1
    candidates = valid = violations = 0
    double_count_hist = Counter()
    surplus_hist = Counter()
    joint_hist = Counter()
    profile_hist = Counter()
    min_slack_by_d = {}
    min_witness_by_d = {}
    max_d = 0
    double_certificates = 0

    for generators in product(range(1, full + 1), repeat=m):
        candidates += 1
        if reduce(or_, generators, 0) != full:
            continue
        if not connected(generators) or not has_c4(generators):
            continue

        valid += 1
        fibres = fibre_map(generators)
        sizes = [len(fibre) for fibre in fibres.values()]
        doubles = sum(n == 2 for n in sizes)
        surplus = sum((n - 1) * (n - 3) for n in sizes if n >= 4)
        slack = surplus - doubles
        profile = tuple(sorted(Counter(sizes).items()))

        assert all(
            double_fibre_certificate(generators, fibre) is not None
            for fibre in fibres.values() if len(fibre) == 2
        )
        double_certificates += doubles
        if slack < 0:
            violations += 1

        double_count_hist[doubles] += 1
        surplus_hist[surplus] += 1
        joint_hist[(doubles, surplus, slack)] += 1
        profile_hist[profile] += 1
        max_d = max(max_d, doubles)
        if doubles not in min_slack_by_d or slack < min_slack_by_d[doubles]:
            min_slack_by_d[doubles] = slack
            min_witness_by_d[doubles] = generators

    return {
        "ordered_candidates": candidates,
        "connected_covering_C4_families": valid,
        "violations": violations,
        "double_fibre_count_histogram": dict(sorted(double_count_hist.items())),
        "minimum_slack_by_double_fibre_count": dict(sorted(min_slack_by_d.items())),
        "witness_masks_for_minimum_slack": dict(sorted(min_witness_by_d.items())),
        "maximum_number_of_double_fibres": max_d,
        "total_double_fibre_certificates": double_certificates,
        "distinct_fibre_profiles": len(profile_hist),
        "profile_multiplicity_total": sum(profile_hist.values()),
        "joint_histogram": [
            {"double_fibres": d, "large_fibre_surplus": p, "slack": s, "families": count}
            for (d, p, s), count in sorted(joint_hist.items())
        ],
    }


def main():
    result = census_4x4()
    assert result["ordered_candidates"] == 50625
    assert result["connected_covering_C4_families"] == 30613
    assert result["violations"] == 0
    assert result["double_fibre_count_histogram"] == {0: 11221, 1: 13104, 2: 5328, 3: 960}
    assert result["minimum_slack_by_double_fibre_count"] == {0: 0, 1: 5, 2: 13, 3: 3}
    assert result["maximum_number_of_double_fibres"] == 3
    assert result["distinct_fibre_profiles"] == 54
    assert result["profile_multiplicity_total"] == 30613
    print(result)


if __name__ == "__main__":
    main()
