#!/usr/bin/env python3
"""AH.7.306: count external covers above a double fibre."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from functools import reduce
from operator import or_


def union_of_subset(generators, subset):
    union = 0
    for i, generator in enumerate(generators):
        if subset >> i & 1:
            union |= generator
    return union


def fibres_of(generators):
    fibres = {}
    for subset in range(1 << len(generators)):
        union = union_of_subset(generators, subset)
        fibres.setdefault(union, []).append(subset)
    return fibres


def connected(generators):
    seen, stack = 1, [0]
    while stack:
        i = stack.pop()
        for j in range(len(generators)):
            if not (seen >> j) & 1 and generators[i] & generators[j]:
                seen |= 1 << j
                stack.append(j)
    return seen == (1 << len(generators)) - 1


def double_fibre_parameters(fibres):
    result = []
    for y, reps in fibres.items():
        if len(reps) != 2:
            continue
        difference = reps[0] ^ reps[1]
        if difference == 0 or difference & (difference - 1):
            raise AssertionError("Double fibre is not a Boolean-lattice edge")
        toggle = difference.bit_length() - 1
        lower = reps[0] & ~(1 << toggle)
        result.append((y, lower, toggle))
    return result


def external_cover_count(generators, y, lower, toggle, z):
    """Count J subset R with union_{j in J}(B_j\\Y)=Z\\Y."""
    x = z & ~y
    outside = [j for j in range(len(generators))
               if not (lower >> j & 1) and j != toggle]
    count = 0
    for choice in range(1 << len(outside)):
        union = 0
        for k, j in enumerate(outside):
            if choice >> k & 1:
                union |= generators[j] & ~y
        count += union == x
    return count


def audit_family(generators):
    fibres = fibres_of(generators)
    incidence_histogram = Counter()
    incidences = 0
    violations = 0
    max_covers = 0
    tight_examples = {}
    for y, lower, toggle in double_fibre_parameters(fibres):
        for z, reps in fibres.items():
            if y & z != y:
                continue
            c = external_cover_count(generators, y, lower, toggle, z)
            n = len(reps)
            incidence_histogram[(c, n)] += 1
            incidences += 1
            violations += n < 2 * c
            max_covers = max(max_covers, c)
            if n == 2 * c:
                tight_examples.setdefault(c, (generators, y, z, n))
    return incidence_histogram, incidences, violations, max_covers, tight_examples


def census_5x5():
    examined = admissible = families_with_double = 0
    total_incidences = violations = 0
    max_covers = 0
    histogram = Counter()
    tight_examples = {}
    for generators in combinations_with_replacement(range(1, 32), 5):
        examined += 1
        if reduce(or_, generators, 0) != 31 or not connected(generators):
            continue
        if not any((generators[i] & generators[j]).bit_count() >= 2
                   for i, j in combinations(range(5), 2)):
            continue
        admissible += 1
        local, incidences, bad, local_max, local_tight = audit_family(generators)
        if not local:
            continue
        families_with_double += 1
        total_incidences += incidences
        violations += bad
        max_covers = max(max_covers, local_max)
        histogram.update(local)
        for c, example in local_tight.items():
            tight_examples.setdefault(c, example)

    by_cover_count = Counter()
    minimum_multiplicity = {}
    for (c, n), count in histogram.items():
        by_cover_count[c] += count
        minimum_multiplicity[c] = min(minimum_multiplicity.get(c, n), n)

    return {
        "multisets_examined": examined,
        "connected_covering_C4": admissible,
        "families_with_double_fibres": families_with_double,
        "upper_cone_incidences": total_incidences,
        "incidences_violating_n_ge_2c": violations,
        "maximum_external_cover_count": max_covers,
        "incidences_by_c": dict(sorted(by_cover_count.items())),
        "minimum_upper_fibre_multiplicity_by_c": dict(sorted(minimum_multiplicity.items())),
        "incidences_with_c_ge_2": sum(v for (c, n), v in histogram.items() if c >= 2),
        "incidences_with_c_1_and_n_2_or_3": sum(
            v for (c, n), v in histogram.items() if c == 1 and n in (2, 3)
        ),
        "tight_example_cover_counts": sorted(tight_examples),
    }


def main():
    result = census_5x5()
    assert result["multisets_examined"] == 324632
    assert result["connected_covering_C4"] == 246239
    assert result["families_with_double_fibres"] == 167065
    assert result["upper_cone_incidences"] == 951920
    assert result["incidences_violating_n_ge_2c"] == 0
    assert result["maximum_external_cover_count"] == 7
    assert result["incidences_by_c"] == {
        1: 534290, 2: 37080, 3: 191160, 4: 49020,
        5: 36960, 6: 39120, 7: 64290,
    }
    assert result["minimum_upper_fibre_multiplicity_by_c"] == {
        1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14,
    }
    assert result["incidences_with_c_ge_2"] == 417630
    print(result)


if __name__ == "__main__":
    main()
