#!/usr/bin/env python3
"""Prove and verify the universal collision-energy identity for union maps."""

from collections import Counter
from itertools import product


def fibre_sizes(generators):
    """Return multiplicities of all fibres of S -> union_{i in S} B_i.

    Each generator is represented by a nonnegative integer bitmask.
    """
    m = len(generators)
    counts = Counter()
    for subset in range(1 << m):
        union = 0
        for i, generator in enumerate(generators):
            if subset & (1 << i):
                union |= generator
        counts[union] += 1
    return tuple(sorted(counts.values()))


def statistics(generators):
    sizes = fibre_sizes(generators)
    domain_size = 1 << len(generators)
    mu = len(sizes)
    deficit = domain_size - mu
    energy = sum(n * (n - 1) // 2 for n in sizes)
    excess = 2 * energy - 3 * deficit
    identity_rhs = sum((n - 1) * (n - 3) for n in sizes)
    return {
        "fibre_sizes": sizes,
        "mu": mu,
        "deficit": deficit,
        "energy": energy,
        "excess": excess,
        "identity_rhs": identity_rhs,
    }


def exhaustive_small_check(max_m=3):
    checked = 0
    equality = 0
    for m in range(max_m + 1):
        universe_masks = range(1 << max_m)
        for generators in product(universe_masks, repeat=m):
            result = statistics(generators)
            sizes = result["fibre_sizes"]
            assert all(n != 2 for n in sizes)
            assert result["excess"] == result["identity_rhs"]
            assert result["excess"] >= 0
            equality += result["excess"] == 0
            checked += 1
    return checked, equality


def main():
    checked, equality = exhaustive_small_check()
    equality_example = statistics((1, 1))
    strict_example = statistics((1, 1, 1))
    assert equality_example["fibre_sizes"] == (1, 3)
    assert equality_example["excess"] == 0
    assert strict_example["fibre_sizes"] == (1, 7)
    assert strict_example["excess"] == 21
    print({
        "small_union_maps_checked": checked,
        "maps_with_identity_equality": equality,
        "no_fibre_of_size_two": True,
        "identity_2E_minus_3Delta": "sum((n-1)*(n-3) over fibres)",
        "two_equal_generators": equality_example,
        "three_equal_generators": strict_example,
    })


if __name__ == "__main__":
    main()
