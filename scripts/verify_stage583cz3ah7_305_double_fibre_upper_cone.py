#!/usr/bin/env python3
"""AH.7.305: inclusion structure forced by double fibres."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from functools import reduce
from operator import or_


def connected(generators):
    seen, stack = 1, [0]
    while stack:
        i = stack.pop()
        for j in range(len(generators)):
            if not (seen >> j) & 1 and generators[i] & generators[j]:
                seen |= 1 << j
                stack.append(j)
    return seen == (1 << len(generators)) - 1


def union_of_subset(generators, subset):
    union = 0
    for i, generator in enumerate(generators):
        if subset >> i & 1:
            union |= generator
    return union


def fibres_of(generators):
    fibres = {}
    for subset in range(1 << len(generators)):
        union = 0
        for i, generator in enumerate(generators):
            if subset >> i & 1:
                union |= generator
        fibres.setdefault(union, []).append(subset)
    return fibres


def double_fibre_data(fibres):
    """Map each double union to its unique toggled generator index."""
    data = {}
    for union, reps in fibres.items():
        if len(reps) != 2:
            continue
        difference = reps[0] ^ reps[1]
        if difference == 0 or difference & (difference - 1):
            raise AssertionError("A double fibre must differ in one index")
        data[union] = difference.bit_length() - 1
    return data


def extend_double_pair(generators, lower_rep, toggle_index, upper_rep):
    """Construct two representations of an upper union, differing by i."""
    base = lower_rep | (upper_rep & ~(1 << toggle_index))
    return base, base | (1 << toggle_index)


def verify_upper_cone(generators, fibres, double_data):
    """Check the proven upper-cone lemma on every represented superset."""
    checked_supersets = 0
    nested_double_pairs = 0
    for y, i in double_data.items():
        for z, reps in fibres.items():
            if y & z != y:
                continue
            checked_supersets += 1
            if len(reps) < 2:
                raise AssertionError(("singleton upper fibre", y, z))
            if len(reps) == 2:
                difference = reps[0] ^ reps[1]
                if difference != (1 << i):
                    raise AssertionError(("nested double fibres changed toggle", y, z))
                if y != z:
                    nested_double_pairs += 1
    return checked_supersets, nested_double_pairs


def longest_double_chain(double_data):
    """Longest strict inclusion chain among double unions."""
    best = 0
    for i in set(double_data.values()):
        unions = [y for y, toggle in double_data.items() if toggle == i]
        dp = {}
        for y in sorted(unions, key=int.bit_count):
            dp[y] = 1 + max(
                (dp[x] for x in unions
                 if x != y and x & y == x and x.bit_count() < y.bit_count()),
                default=0,
            )
            best = max(best, dp[y])
    return best


def census_5x5():
    examined = admissible = with_doubles = 0
    upper_cone_checks = nested_pairs = 0
    maximum_doubles = maximum_chain = 0
    toggle_class_histogram = Counter()
    top_fibre_histogram = Counter()
    for generators in combinations_with_replacement(range(1, 32), 5):
        examined += 1
        if reduce(or_, generators, 0) != 31 or not connected(generators):
            continue
        if not any((generators[i] & generators[j]).bit_count() >= 2
                   for i, j in combinations(range(5), 2)):
            continue
        admissible += 1
        fibres = fibres_of(generators)
        double_data = double_fibre_data(fibres)
        if not double_data:
            continue
        with_doubles += 1
        maximum_doubles = max(maximum_doubles, len(double_data))
        toggle_class_histogram[len(set(double_data.values()))] += 1
        top_fibre_histogram[len(fibres[31])] += 1
        checks, pairs = verify_upper_cone(generators, fibres, double_data)
        upper_cone_checks += checks
        nested_pairs += pairs
        maximum_chain = max(maximum_chain, longest_double_chain(double_data))

    return {
        "multisets_examined": examined,
        "connected_covering_C4": admissible,
        "families_with_double_fibres": with_doubles,
        "maximum_double_fibres": maximum_doubles,
        "upper_cone_incidences_checked": upper_cone_checks,
        "nested_double_union_pairs": nested_pairs,
        "maximum_nested_double_chain": maximum_chain,
        "families_by_number_of_toggle_indices": dict(sorted(toggle_class_histogram.items())),
        "minimum_top_fibre_multiplicity": min(
            n for n, count in top_fibre_histogram.items() if count
        ),
        "top_fibre_multiplicity_histogram": dict(sorted(top_fibre_histogram.items())),
    }


def main():
    result = census_5x5()
    assert result["multisets_examined"] == 324632
    assert result["connected_covering_C4"] == 246239
    assert result["families_with_double_fibres"] == 167065
    assert result["maximum_double_fibres"] == 8
    assert result["nested_double_union_pairs"] == 104280
    assert result["maximum_nested_double_chain"] == 3
    assert result["minimum_top_fibre_multiplicity"] == 4
    assert result["families_by_number_of_toggle_indices"] == {
        1: 134935, 2: 31770, 3: 360
    }
    print(result)


if __name__ == "__main__":
    main()
