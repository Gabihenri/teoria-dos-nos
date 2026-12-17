#!/usr/bin/env python3
"""Audit the collision-energy identity and the C4-restricted 4x4 case."""

from collections import Counter
from itertools import combinations, product
from functools import reduce
from operator import or_


def fibre_sizes(generators):
    counts = Counter()
    for subset in range(1 << len(generators)):
        union = 0
        for i, generator in enumerate(generators):
            if subset & (1 << i):
                union |= generator
        counts[union] += 1
    return tuple(sorted(counts.values()))


def statistics(generators):
    sizes = fibre_sizes(generators)
    mu = len(sizes)
    deficit = (1 << len(generators)) - mu
    energy = sum(n * (n - 1) // 2 for n in sizes)
    identity_rhs = sum((n - 1) * (n - 3) for n in sizes)
    return {
        "fibre_sizes": sizes,
        "mu": mu,
        "deficit": deficit,
        "energy": energy,
        "excess": 2 * energy - 3 * deficit,
        "identity_rhs": identity_rhs,
    }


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


def small_identity_check():
    checked = 0
    for m in range(4):
        masks = range(1, 1 << m)
        for generators in product(masks, repeat=m):
            result = statistics(generators)
            assert result["excess"] == result["identity_rhs"]
            checked += 1
    return checked


def c4_census_4x4():
    m = 4
    full = (1 << m) - 1
    candidates = connected_covering_c4 = violations = equalities = 0
    minimum_excess = None
    minimum_witness = None
    for generators in product(range(1, full + 1), repeat=m):
        candidates += 1
        if reduce(or_, generators, 0) != full:
            continue
        if not connected(generators) or not has_c4(generators):
            continue
        connected_covering_c4 += 1
        result = statistics(generators)
        if result["excess"] < 0:
            violations += 1
        if result["excess"] == 0:
            equalities += 1
        if minimum_excess is None or result["excess"] < minimum_excess:
            minimum_excess = result["excess"]
            minimum_witness = generators
    return {
        "ordered_candidates": candidates,
        "connected_covering_C4_families": connected_covering_c4,
        "violations": violations,
        "equalities": equalities,
        "minimum_excess": minimum_excess,
        "minimum_witness_masks": minimum_witness,
    }


def main():
    checked = small_identity_check()
    universal_counterexample = statistics((1, 3))
    assert universal_counterexample["fibre_sizes"] == (1, 1, 2)
    assert universal_counterexample["deficit"] == 1
    assert universal_counterexample["energy"] == 1
    assert universal_counterexample["excess"] == -1

    c4_result = c4_census_4x4()
    assert c4_result == {
        "ordered_candidates": 50625,
        "connected_covering_C4_families": 30613,
        "violations": 0,
        "equalities": 144,
        "minimum_excess": 0,
        "minimum_witness_masks": (3, 3, 5, 9),
    }
    print({
        "small_maps_identity_checks": checked,
        "universal_inequality_refuted_by": universal_counterexample,
        "C4_restricted_4x4_census": c4_result,
        "identity": "2E-3Delta = sum((n_Y-1)*(n_Y-3))",
    })


if __name__ == "__main__":
    main()
