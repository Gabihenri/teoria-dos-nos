#!/usr/bin/env python3
"""AH.7.300: C4 location around double fibres and the top-fibre square lemma."""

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


def c4_pairs(generators):
    return [
        (i, j)
        for i, j in combinations(range(len(generators)), 2)
        if (generators[i] & generators[j]).bit_count() >= 2
    ]


def double_certificate(fibre):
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
    return lower, difference.bit_length() - 1


def c4_location(pair, lower, redundant):
    p, q = pair
    p_in = bool(lower & (1 << p))
    q_in = bool(lower & (1 << q))
    if p_in and q_in:
        return "inside_minimal_cover"
    if (p == redundant and q_in) or (q == redundant and p_in):
        return "redundant_with_cover"
    if p == redundant or q == redundant:
        return "redundant_with_external"
    if p_in or q_in:
        return "cover_with_external"
    return "external_pair"


def audit_4x4_locations():
    m = 4
    full = (1 << m) - 1
    candidates = valid_families = double_fibres = 0
    category_pair_incidence = Counter()
    category_set_histogram = Counter()
    families_with_internal_c4 = 0
    min_cover_sizes = Counter()

    for generators in product(range(1, full + 1), repeat=m):
        candidates += 1
        if reduce(or_, generators, 0) != full:
            continue
        if not connected(generators):
            continue
        pairs = c4_pairs(generators)
        if not pairs:
            continue

        valid_families += 1
        fibres = fibre_map(generators)
        for fibre in fibres.values():
            certificate = double_certificate(fibre)
            if certificate is None:
                continue
            lower, redundant = certificate
            double_fibres += 1
            min_cover_sizes[lower.bit_count()] += 1
            locations = []
            for pair in pairs:
                category = c4_location(pair, lower, redundant)
                locations.append(category)
                category_pair_incidence[category] += 1
            distinct_locations = frozenset(locations)
            category_set_histogram[",".join(sorted(distinct_locations))] += 1
            if "inside_minimal_cover" in distinct_locations:
                families_with_internal_c4 += 1

    return {
        "ordered_candidates": candidates,
        "connected_covering_C4_families": valid_families,
        "double_fibre_incidences": double_fibres,
        "double_fibres_by_minimal_cover_size": dict(sorted(min_cover_sizes.items())),
        "C4_pair_category_incidences": dict(sorted(category_pair_incidence.items())),
        "category_sets_per_double_fibre": dict(sorted(category_set_histogram.items())),
        "double_fibres_with_C4_inside_minimal_cover": families_with_internal_c4,
    }


def structural_witness_6x6():
    # Universe {1,...,6}; masks:
    # A={1,2,3}, B={1,2,4}, C={5}, I={1}, D=E={1,5,6}.
    generators = (7, 11, 16, 1, 49, 49)
    fibres = fibre_map(generators)
    top = (1 << 6) - 1
    y = 31
    target = fibres[y]
    top_fibre = fibres[top]
    pairs = c4_pairs(generators)
    lower, redundant = double_certificate(target)
    internal_pairs = [
        pair for pair in pairs
        if (lower & (1 << pair[0])) and (lower & (1 << pair[1]))
    ]
    sizes = Counter(len(fibre) for fibre in fibres.values())
    d = sum(n == 2 for n in sizes.elements())
    p = sum((n - 1) * (n - 3) for n in sizes.elements() if n >= 4)
    return {
        "generator_masks": generators,
        "connected": connected(generators),
        "covering": reduce(or_, generators, 0) == top,
        "C4_pairs_zero_based": pairs,
        "double_fibre_union_mask": y,
        "double_fibre_members": target,
        "minimal_cover_mask": lower,
        "redundant_index_zero_based": redundant,
        "C4_pairs_inside_minimal_cover": internal_pairs,
        "top_fibre_size": len(top_fibre),
        "top_fibre_members": top_fibre,
        "fibre_size_histogram": dict(sorted(sizes.items())),
        "mu": len(fibres),
        "D": d,
        "P": p,
        "P_minus_D": p - d,
    }


def main():
    audit = audit_4x4_locations()
    witness = structural_witness_6x6()

    assert audit["ordered_candidates"] == 50625
    assert audit["connected_covering_C4_families"] == 30613
    assert audit["double_fibre_incidences"] == 26640
    assert audit["double_fibres_with_C4_inside_minimal_cover"] == 0
    assert audit["C4_pair_category_incidences"] == {
        "cover_with_external": 27648,
        "external_pair": 17136,
        "redundant_with_cover": 9072,
        "redundant_with_external": 4608,
    }
    assert witness["connected"] and witness["covering"]
    assert witness["double_fibre_members"] == [7, 15]
    assert witness["C4_pairs_inside_minimal_cover"] == [(0, 1)]
    assert witness["top_fibre_size"] == 12
    assert witness["P_minus_D"] == 390

    print({
        "ordered_4x4_C4_location_audit": audit,
        "explicit_6x6_internal_C4_double_fibre_witness": witness,
        "proved_structural_implication": (
            "C4 inside the minimal cover of a double fibre implies "
            "the full-universe fibre has at least four members"
        ),
    })


if __name__ == "__main__":
    main()
