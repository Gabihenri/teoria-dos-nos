#!/usr/bin/env python3
"""AH.7.307: decompose upper-fibre multiplicity by external covers."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from functools import reduce
from operator import or_


def union_subset(g, mask):
    out = 0
    for i, b in enumerate(g):
        if mask >> i & 1:
            out |= b
    return out


def fibres(g):
    out = {}
    for s in range(1 << len(g)):
        out.setdefault(union_subset(g, s), []).append(s)
    return out


def connected(g):
    seen, stack = 1, [0]
    while stack:
        i = stack.pop()
        for j in range(len(g)):
            if not (seen >> j) & 1 and g[i] & g[j]:
                seen |= 1 << j
                stack.append(j)
    return seen == (1 << len(g)) - 1


def cover_decomposition(g, y, lower, toggle, z):
    if y & z != y:
        return []
    m = len(g)
    internal_mask = lower | (1 << toggle)
    internal = [i for i in range(m) if internal_mask >> i & 1]
    external = [i for i in range(m) if not (internal_mask >> i & 1)]
    x = z & ~y
    contributions = []
    for choice in range(1 << len(external)):
        j = 0
        ext_union = 0
        for k, index in enumerate(external):
            if choice >> k & 1:
                j |= 1 << index
                ext_union |= g[index] & ~y
        if ext_union != x:
            continue
        q = 0
        for choice_internal in range(1 << len(internal)):
            k_mask = 0
            for t, index in enumerate(internal):
                if choice_internal >> t & 1:
                    k_mask |= 1 << index
            if union_subset(g, k_mask | j) == z:
                q += 1
        contributions.append((j, q))
    return contributions

def audit():
    examined = admissible = families = incidences = 0
    q_hist = Counter()
    c_hist = Counter()
    identity_failures = 0
    unique_cover_q_hist = Counter()
    multi_cover_q_hist = Counter()
    min_q_by_c = {}
    max_q = 0
    for g in combinations_with_replacement(range(1, 32), 5):
        examined += 1
        if reduce(or_, g, 0) != 31 or not connected(g):
            continue
        if not any((g[i] & g[j]).bit_count() >= 2
                   for i, j in combinations(range(5), 2)):
            continue
        admissible += 1
        f = fibres(g)
        double = []
        for y, reps in f.items():
            if len(reps) == 2:
                diff = reps[0] ^ reps[1]
                if diff & (diff - 1):
                    raise AssertionError("double fibre is not an edge")
                i = diff.bit_length() - 1
                s = reps[0] & ~(1 << i)
                double.append((y, s, i))
        if double:
            families += 1
        for y, s, i in double:
            for z, reps in f.items():
                if y & z != y:
                    continue
                pieces = cover_decomposition(g, y, s, i, z)
                if not pieces:
                    raise AssertionError("No external cover for an upper image")
                c = len(pieces)
                n = len(reps)
                total = sum(q for _, q in pieces)
                incidences += 1
                identity_failures += total != n
                c_hist[c] += 1
                min_q_by_c[c] = min(min_q_by_c.get(c, min(q for _, q in pieces)),
                                    min(q for _, q in pieces))
                for _, q in pieces:
                    q_hist[q] += 1
                    max_q = max(max_q, q)
                if c == 1:
                    unique_cover_q_hist[pieces[0][1]] += 1
                else:
                    multi_cover_q_hist.update(q for _, q in pieces)
    return {
        "multisets_examined": examined,
        "connected_covering_C4": admissible,
        "families_with_double_fibres": families,
        "upper_cone_incidences": incidences,
        "decomposition_identity_failures": identity_failures,
        "external_cover_incidences_by_c": dict(sorted(c_hist.items())),
        "internal_multiplicity_q_distribution": dict(sorted(q_hist.items())),
        "minimum_q_by_c": dict(sorted(min_q_by_c.items())),
        "maximum_q": max_q,
        "unique_external_cover_incidence_q_distribution": dict(sorted(unique_cover_q_hist.items())),
        "multi_external_cover_incidence_q_distribution": dict(sorted(multi_cover_q_hist.items())),
    }


if __name__ == "__main__":
    result = audit()
    assert result["multisets_examined"] == 324632
    assert result["connected_covering_C4"] == 246239
    assert result["families_with_double_fibres"] == 167065
    assert result["upper_cone_incidences"] == 951920
    assert result["decomposition_identity_failures"] == 0
    assert min(result["internal_multiplicity_q_distribution"]) == 2
    assert result["minimum_q_by_c"][1] == 2
    print(result)
