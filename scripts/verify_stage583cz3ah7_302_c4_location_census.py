#!/usr/bin/env python3
"""AH.7.302: exact 5x5 census of the non-internal C4 locations of double fibres."""

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement

CATEGORIES = (
    "internal",
    "redundant_cover",
    "redundant_external",
    "cover_external",
    "external",
)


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


def double_certificate(members):
    if len(members) != 2:
        return None
    a, b = members
    if a & b == a:
        lower, upper = a, b
    elif a & b == b:
        lower, upper = b, a
    else:
        return None
    difference = upper ^ lower
    if difference.bit_count() != 1:
        return None
    return lower, difference.bit_length() - 1


def c4_categories(generators, lower, redundant):
    categories = set()
    for i, j in combinations(range(len(generators)), 2):
        if (generators[i] & generators[j]).bit_count() < 2:
            continue
        i_in = bool(lower & (1 << i))
        j_in = bool(lower & (1 << j))
        if i_in and j_in:
            categories.add("internal")
        elif (i == redundant and j_in) or (j == redundant and i_in):
            categories.add("redundant_cover")
        elif i == redundant or j == redundant:
            categories.add("redundant_external")
        elif i_in or j_in:
            categories.add("cover_external")
        else:
            categories.add("external")
    return categories


def witness_5x5():
    generators = (1, 3, 5, 9, 19)
    fibres = fibre_map(generators)
    rows = []
    for union, members in sorted(fibres.items()):
        certificate = double_certificate(members)
        if certificate is None:
            continue
        lower, redundant = certificate
        rows.append({
            "union_mask": union,
            "representatives": members,
            "minimal_cover_indices_zero_based": [
                i for i in range(len(generators)) if lower & (1 << i)
            ],
            "redundant_index_zero_based": redundant,
            "C4_categories": sorted(c4_categories(generators, lower, redundant)),
        })
    sizes = [len(members) for members in fibres.values()]
    d = sum(n == 2 for n in sizes)
    p = sum((n - 1) * (n - 3) for n in sizes if n >= 4)
    return {
        "generator_masks": generators,
        "connected": connected(generators),
        "covering": (generators[0] | generators[1] | generators[2] |
                     generators[3] | generators[4]) == 31,
        "C4_pairs_zero_based": [
            (i, j) for i, j in combinations(range(5), 2)
            if (generators[i] & generators[j]).bit_count() >= 2
        ],
        "mu": len(fibres),
        "top_fibre_members": fibres[31],
        "top_fibre_size": len(fibres[31]),
        "D": d,
        "P": p,
        "P_minus_D": p - d,
        "fibre_size_histogram": dict(sorted(Counter(sizes).items())),
        "double_fibre_certificates": rows,
    }


def census_5x5_locations():
    m, full = 5, 31
    examined = valid = 0
    family_counts = Counter()
    incidence_counts = Counter()
    minimum_top_size = {category: None for category in CATEGORIES}
    maximum_category_doubles = Counter()
    minimum_top_slack = {category: None for category in CATEGORIES}
    minimum_global_slack = {category: None for category in CATEGORIES}
    top_slack_witness = {}
    global_slack_witness = {}

    for generators in combinations_with_replacement(range(1, full + 1), m):
        examined += 1
        union_all = 0
        for generator in generators:
            union_all |= generator
        if union_all != full or not connected(generators):
            continue
        if not any(
            (generators[i] & generators[j]).bit_count() >= 2
            for i, j in combinations(range(m), 2)
        ):
            continue
        valid += 1

        fibres = fibre_map(generators)
        sizes = [len(members) for members in fibres.values()]
        top_size = len(fibres[full])
        top_energy = (top_size - 1) * (top_size - 3) if top_size >= 4 else 0
        d_total = sum(n == 2 for n in sizes)
        p_total = sum((n - 1) * (n - 3) for n in sizes if n >= 4)
        global_slack = p_total - d_total

        category_counts = Counter()
        for members in fibres.values():
            certificate = double_certificate(members)
            if certificate is None:
                continue
            lower, redundant = certificate
            for category in c4_categories(generators, lower, redundant):
                category_counts[category] += 1

        for category, count in category_counts.items():
            family_counts[category] += 1
            incidence_counts[category] += count
            old_min = minimum_top_size[category]
            minimum_top_size[category] = (
                top_size if old_min is None else min(old_min, top_size)
            )
            maximum_category_doubles[category] = max(
                maximum_category_doubles[category], count
            )

            top_slack = top_energy - count
            old_top = minimum_top_slack[category]
            if old_top is None or top_slack < old_top:
                minimum_top_slack[category] = top_slack
                top_slack_witness[category] = {
                    "generator_masks": generators,
                    "top_fibre_size": top_size,
                    "category_double_fibres": count,
                    "top_fibre_energy": top_energy,
                }

            old_global = minimum_global_slack[category]
            if old_global is None or global_slack < old_global:
                minimum_global_slack[category] = global_slack
                global_slack_witness[category] = {
                    "generator_masks": generators,
                    "category_double_fibres": count,
                    "P": p_total,
                    "D": d_total,
                    "P_minus_D": global_slack,
                    "fibre_size_histogram": dict(sorted(Counter(sizes).items())),
                }

    return {
        "multisets_examined": examined,
        "connected_covering_C4_multisets": valid,
        "family_counts_by_category": dict(sorted(family_counts.items())),
        "double_fibre_incidences_by_category": dict(sorted(incidence_counts.items())),
        "minimum_top_fibre_size_by_category": minimum_top_size,
        "maximum_category_double_fibres_per_family": dict(sorted(maximum_category_doubles.items())),
        "minimum_top_energy_minus_category_count": minimum_top_slack,
        "top_energy_counterexamples": top_slack_witness,
        "minimum_global_P_minus_D_by_category": minimum_global_slack,
        "global_slack_witnesses": global_slack_witness,
    }


def main():
    result = census_5x5_locations()
    assert result["multisets_examined"] == 324632
    assert result["connected_covering_C4_multisets"] == 246239
    assert result["family_counts_by_category"] == {
        "cover_external": 151545,
        "external": 157395,
        "internal": 11085,
        "redundant_cover": 87450,
        "redundant_external": 55760,
    }
    assert result["double_fibre_incidences_by_category"] == {
        "cover_external": 276360,
        "external": 280810,
        "internal": 12150,
        "redundant_cover": 134920,
        "redundant_external": 81180,
    }
    assert result["minimum_top_fibre_size_by_category"] == {
        "internal": 6,
        "redundant_cover": 6,
        "redundant_external": 6,
        "cover_external": 4,
        "external": 4,
    }
    assert result["minimum_top_energy_minus_category_count"] == {
        "internal": 14,
        "redundant_cover": 12,
        "redundant_external": 12,
        "cover_external": -1,
        "external": 0,
    }
    assert result["minimum_global_P_minus_D_by_category"] == {
        "internal": 40,
        "redundant_cover": 27,
        "redundant_external": 38,
        "cover_external": 5,
        "external": 5,
    }
    witness = witness_5x5()
    assert witness["connected"] and witness["covering"]
    assert witness["C4_pairs_zero_based"] == [(1, 4)]
    assert witness["top_fibre_size"] == 4
    assert witness["D"] == 7
    assert witness["P"] == 12
    assert witness["P_minus_D"] == 5
    print({"location_census": result, "explicit_counterexample_to_top_only_compensation": witness})


if __name__ == "__main__":
    main()
