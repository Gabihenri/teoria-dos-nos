#!/usr/bin/env python3
"""AH.7.303: exact 5x5 capacitated matching of double fibres to larger fibres."""

from collections import Counter, defaultdict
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


def fibre_map(generators):
    fibres = defaultdict(list)
    for subset in range(1 << len(generators)):
        union = 0
        for i, generator in enumerate(generators):
            if subset & (1 << i):
                union |= generator
        fibres[union].append(subset)
    return fibres


def capacitated_fibre_matching(fibres):
    """Match each size-2 fibre Y to a capacity slot of a larger fibre Z⊇Y.

    A fibre of multiplicity n>=4 contributes (n-1)(n-3) distinct slots.
    The implementation expands those slots and uses augmenting paths, so
    success certifies a genuine injective assignment.
    """
    doubles = sorted(union for union, members in fibres.items() if len(members) == 2)
    slots = []
    capacities = {}
    for union, members in sorted(fibres.items()):
        n = len(members)
        capacity = (n - 1) * (n - 3) if n >= 4 else 0
        capacities[union] = capacity
        slots.extend([union] * capacity)

    adjacency = {
        double_union: [
            slot_index
            for slot_index, large_union in enumerate(slots)
            if double_union & large_union == double_union
        ]
        for double_union in doubles
    }
    matched_slot = [-1] * len(slots)

    def augment(double_union, seen_slots):
        for slot_index in adjacency[double_union]:
            if slot_index in seen_slots:
                continue
            seen_slots.add(slot_index)
            previous = matched_slot[slot_index]
            if previous < 0 or augment(previous, seen_slots):
                matched_slot[slot_index] = double_union
                return True
        return False

    # Fewest-neighbours-first is deterministic and speeds up the search.
    for double_union in sorted(doubles, key=lambda y: (len(adjacency[y]), y)):
        if not augment(double_union, set()):
            return {
                "matched": False,
                "double_unions": doubles,
                "capacities": capacities,
                "assignment": {},
                "unmatched_union": double_union,
            }

    assignment = defaultdict(list)
    for slot_index, double_union in enumerate(matched_slot):
        if double_union >= 0:
            assignment[slots[slot_index]].append(double_union)

    return {
        "matched": True,
        "double_unions": doubles,
        "capacities": capacities,
        "assignment": {union: sorted(values) for union, values in sorted(assignment.items())},
        "unmatched_union": None,
    }


def witness_assignment():
    generators = (1, 3, 5, 9, 19)
    fibres = fibre_map(generators)
    matching = capacitated_fibre_matching(fibres)
    sizes = [len(members) for members in fibres.values()]
    return {
        "generator_masks": generators,
        "connected": connected(generators),
        "covering": (generators[0] | generators[1] | generators[2] |
                     generators[3] | generators[4]) == 31,
        "double_unions": matching["double_unions"],
        "assignment": matching["assignment"],
        "top_fibre_capacity": matching["capacities"][31],
        "D": sum(n == 2 for n in sizes),
        "P": sum((n - 1) * (n - 3) for n in sizes if n >= 4),
        "P_minus_D": (
            sum((n - 1) * (n - 3) for n in sizes if n >= 4)
            - sum(n == 2 for n in sizes)
        ),
        "fibre_size_histogram": dict(sorted(Counter(sizes).items())),
    }


def census_5x5_matching():
    examined = valid = with_double_fibres = matched = 0
    double_count_histogram = Counter()
    used_large_fibre_histogram = Counter()
    minimum_global_slack = None
    minimum_slack_witness = None
    maximum_double_fibres = 0

    for generators in combinations_with_replacement(range(1, 32), 5):
        examined += 1
        union_all = 0
        for generator in generators:
            union_all |= generator
        if union_all != 31 or not connected(generators):
            continue
        if not any(
            (generators[i] & generators[j]).bit_count() >= 2
            for i, j in combinations(range(5), 2)
        ):
            continue
        valid += 1

        fibres = fibre_map(generators)
        matching = capacitated_fibre_matching(fibres)
        doubles = len(matching["double_unions"])
        if not doubles:
            continue
        with_double_fibres += 1
        double_count_histogram[doubles] += 1
        maximum_double_fibres = max(maximum_double_fibres, doubles)

        if not matching["matched"]:
            return {
                "multisets_examined": examined,
                "connected_covering_C4_multisets": valid,
                "families_with_double_fibres": with_double_fibres,
                "matching_failure": {
                    "generators": generators,
                    "unmatched_union": matching["unmatched_union"],
                    "double_unions": matching["double_unions"],
                    "capacities": matching["capacities"],
                },
            }

        used_large_fibre_histogram[len(matching["assignment"])] += 1
        sizes = [len(members) for members in fibres.values()]
        p = sum((n - 1) * (n - 3) for n in sizes if n >= 4)
        slack = p - doubles
        if minimum_global_slack is None or slack < minimum_global_slack:
            minimum_global_slack = slack
            minimum_slack_witness = {
                "generators": generators,
                "D": doubles,
                "P": p,
                "P_minus_D": slack,
                "fibre_size_histogram": dict(sorted(Counter(sizes).items())),
                "assignment": matching["assignment"],
            }
        matched += 1

    return {
        "multisets_examined": examined,
        "connected_covering_C4_multisets": valid,
        "families_with_double_fibres": with_double_fibres,
        "families_with_complete_matching": matched,
        "maximum_double_fibres": maximum_double_fibres,
        "double_fibre_count_histogram": dict(sorted(double_count_histogram.items())),
        "number_of_large_fibres_used_histogram": dict(sorted(used_large_fibre_histogram.items())),
        "minimum_global_P_minus_D": minimum_global_slack,
        "minimum_slack_witness": minimum_slack_witness,
        "matching_failure": None,
    }


def main():
    result = census_5x5_matching()
    assert result["multisets_examined"] == 324632
    assert result["connected_covering_C4_multisets"] == 246239
    assert result["families_with_double_fibres"] == 167065
    assert result["families_with_complete_matching"] == 167065
    assert result["maximum_double_fibres"] == 8
    assert result["double_fibre_count_histogram"] == {
        1: 77120, 2: 47865, 3: 25850, 4: 9965,
        5: 4410, 6: 1540, 7: 300, 8: 15,
    }
    assert result["number_of_large_fibres_used_histogram"] == {
        1: 123515, 2: 40740, 3: 2570, 4: 240,
    }
    assert result["minimum_global_P_minus_D"] == 5
    witness = witness_assignment()
    assert witness["assignment"] == {
        19: [3], 23: [5, 7], 27: [9, 11], 31: [13, 15]
    }
    assert witness["top_fibre_capacity"] == 3
    assert witness["D"] == 7 and witness["P"] == 12
    assert witness["P_minus_D"] == 5
    print({"census": result, "explicit_assignment": witness})


if __name__ == "__main__":
    main()
