#!/usr/bin/env python3
"""AH.7.498: exact combinadic ranking of sparse histograms."""
import itertools
import json
import math


def rank_combination(items, n):
    items = tuple(items)
    if not isinstance(n, int) or n < 0:
        raise ValueError("universe size must be nonnegative")
    if any(not isinstance(x, int) for x in items):
        raise ValueError("combination elements must be integers")
    if tuple(sorted(set(items))) != items or any(x < 0 or x >= n for x in items):
        raise ValueError("items must be strictly increasing and inside universe")
    return sum(math.comb(x, i + 1) for i, x in enumerate(items))


def unrank_combination(rank, n, k):
    if not all(isinstance(v, int) for v in (rank, n, k)) or n < 0 or k < 0 or k > n:
        raise ValueError("invalid combination parameters")
    count = math.comb(n, k)
    if rank < 0 or rank >= count:
        raise ValueError("combination rank outside range")
    result = [0] * k
    remainder = rank
    upper = n
    for i in range(k, 0, -1):
        x = upper - 1
        while x >= i and math.comb(x, i) > remainder:
            x -= 1
        if x < i - 1:
            raise AssertionError("unranking failed")
        result[i - 1] = x
        remainder -= math.comb(x, i)
        upper = x
    if remainder != 0:
        raise AssertionError("unranking left nonzero remainder")
    return tuple(result)


def encode_sparse_histogram(entries, universe_size):
    entries = tuple(entries)
    if not isinstance(universe_size, int) or universe_size < 1:
        raise ValueError("universe size must be positive")
    indices = tuple(i for i, _ in entries)
    multiplicities = tuple(m for _, m in entries)
    if not entries:
        raise ValueError("this protocol requires nonempty support")
    if tuple(sorted(set(indices))) != indices or any(i < 0 or i >= universe_size for i in indices):
        raise ValueError("support indices must be strictly increasing and in universe")
    if any(not isinstance(m, int) or m < 1 for m in multiplicities):
        raise ValueError("multiplicities must be positive integers")
    s = len(entries)
    total = sum(multiplicities)
    support_rank = rank_combination(indices, universe_size)
    separators = []
    cumulative = 0
    for m in multiplicities[:-1]:
        cumulative += m
        separators.append(cumulative - 1)
    multiplicity_rank = rank_combination(separators, total - 1)
    return {"support_rank": support_rank, "multiplicity_rank": multiplicity_rank,
            "support_size": s, "total_multiplicity": total}


def decode_sparse_histogram(code, universe_size):
    s = code["support_size"]
    total = code["total_multiplicity"]
    if not isinstance(s, int) or not isinstance(total, int) or s < 1 or total < s:
        raise ValueError("invalid support size or total")
    indices = unrank_combination(code["support_rank"], universe_size, s)
    separators = unrank_combination(code["multiplicity_rank"], total - 1, s - 1)
    multiplicities = []
    previous = -1
    for separator in separators:
        multiplicities.append(separator - previous)
        previous = separator
    multiplicities.append((total - 1) - previous)
    return tuple(zip(indices, multiplicities))


def fixed_width_bits(n):
    if n < 1:
        raise ValueError("range cardinality must be positive")
    return (n - 1).bit_length()


def verify():
    cases = [
        (5, ((0, 2),)),
        (6, ((1, 1), (4, 3))),
        (8, ((0, 2), (3, 1), (7, 2))),
        (10, ((1, 1), (2, 1), (5, 1), (9, 1))),
    ]
    checked = 0
    for universe, entries in cases:
        code = encode_sparse_histogram(entries, universe)
        if decode_sparse_histogram(code, universe) != entries:
            raise AssertionError("sparse histogram round trip failed")
        s = len(entries)
        total = sum(m for _, m in entries)
        support_count = math.comb(universe, s)
        multiplicity_count = math.comb(total - 1, s - 1)
        if not (0 <= code["support_rank"] < support_count):
            raise AssertionError("support rank out of range")
        if not (0 <= code["multiplicity_rank"] < multiplicity_count):
            raise AssertionError("multiplicity rank out of range")
        checked += 1
    # Exhaustively check all supports and positive compositions in small universes.
    exhaustive = 0
    for n in range(1, 7):
        for s in range(1, n + 1):
            for support in itertools.combinations(range(n), s):
                for total in range(s, s + 4):
                    for cuts in itertools.combinations(range(1, total), s - 1):
                        parts = []
                        prev = 0
                        for cut in cuts + (total,):
                            parts.append(cut - prev)
                            prev = cut
                        entries = tuple(zip(support, parts))
                        code = encode_sparse_histogram(entries, n)
                        if decode_sparse_histogram(code, n) != entries:
                            raise AssertionError("exhaustive round trip failed")
                        exhaustive += 1
    return {"fixtures_checked": checked, "exhaustive_histograms_checked": exhaustive,
            "exact_reconstruction": True,
            "support_bits_formula": "ceil(log2(C(K,s)))",
            "multiplicity_bits_formula": "ceil(log2(C(T-1,s-1)))",
            "scope": "Nonempty sparse histograms on a known ordered finite universe, with known support size and total multiplicity."}


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
