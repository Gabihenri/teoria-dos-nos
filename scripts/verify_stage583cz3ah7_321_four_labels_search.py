#!/usr/bin/env python3
"""AH.7.321 exploratory deterministic search for >=4 residual labels in one component.

A search hit is only a candidate. The separate exact verifier is the certificate.
"""
from collections import defaultdict
from itertools import combinations
import random

M = 10
U = (1 << M) - 1
SEED = 7321
SAMPLE_SIZE = 1000


def components(vertices, edges):
    adjacency = {v: [] for v in vertices}
    for a, b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    unseen = set(vertices)
    result = []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        stack = [root]
        component = []
        while stack:
            v = stack.pop()
            component.append(v)
            for w in adjacency[v]:
                if w in unseen:
                    unseen.remove(w)
                    stack.append(w)
        result.append(tuple(sorted(component)))
    return tuple(sorted(result))


def analyze(g):
    unions = [0] * (1 << M)
    for subset in range(1, 1 << M):
        bit = subset & -subset
        unions[subset] = unions[subset ^ bit] | g[bit.bit_length() - 1]
    if unions[-1] != U:
        return None

    overlap_edges = [
        (i, j) for i, j in combinations(range(M), 2) if g[i] & g[j]
    ]
    if len(components(range(M), overlap_edges)) != 1:
        return None
    if not any((g[i] & g[j]).bit_count() >= 2
               for i, j in combinations(range(M), 2)):
        return None

    fibres = defaultdict(list)
    for subset, union in enumerate(unions):
        fibres[union].append(subset)

    for lower, representatives in fibres.items():
        if len(representatives) != 2:
            continue
        difference = representatives[0] ^ representatives[1]
        if difference == 0 or difference & (difference - 1):
            continue
        toggle = difference.bit_length() - 1
        if g[toggle].bit_count() != 3:
            continue
        internal = representatives[0] | representatives[1]
        external_indices = [
            i for i in range(M) if not (internal >> i) & 1
        ]
        residual_slices = defaultdict(list)
        for choice in range(1 << len(external_indices)):
            selected = residual = 0
            for bit, index in enumerate(external_indices):
                if choice & (1 << bit):
                    selected |= 1 << index
                    residual |= g[index] & ~lower
            residual_slices[residual].append(selected)

        for upper in fibres:
            if upper & lower != lower:
                continue
            candidates = residual_slices.get(upper & ~lower, ())
            if len(candidates) != 1:
                continue
            external_slice = candidates[0]
            covers = [
                subset for subset in range(1 << M)
                if not (subset & ~internal)
                and unions[subset | external_slice] == upper
            ]
            cover_set = set(covers)
            essential = [
                subset for subset in covers
                if subset & (1 << toggle)
                and (subset ^ (1 << toggle)) not in cover_set
            ]
            if len(essential) < 4:
                continue
            edges = [
                (a, b) for a, b in combinations(essential, 2)
                if (a ^ b).bit_count() == 1
            ]
            connected_components = components(essential, edges)
            labels = {
                subset: upper & ~unions[
                    (subset ^ (1 << toggle)) | external_slice
                ]
                for subset in essential
            }
            for component in connected_components:
                distinct = {labels[vertex] for vertex in component}
                if len(distinct) >= 4:
                    return {
                        "generators": list(g),
                        "lower_union": lower,
                        "upper_union": upper,
                        "toggle_index_zero_based": toggle,
                        "internal_mask": internal,
                        "external_slice": external_slice,
                        "covers": sorted(covers),
                        "essential_vertices": sorted(essential),
                        "edges": [list(edge) for edge in sorted(edges)],
                        "components": [list(c) for c in connected_components],
                        "residual_labels": labels,
                        "component_with_four_labels": list(component),
                        "distinct_label_count": len(distinct),
                    }
    return None


def verify():
    rng = random.Random(SEED)
    for trial in range(1, SAMPLE_SIZE + 1):
        generators = tuple(rng.randint(1, U) for _ in range(M))
        witness = analyze(generators)
        if witness is not None:
            return {
                "seed": SEED,
                "sample_size": SAMPLE_SIZE,
                "trial_of_first_witness": trial,
                "witness": witness,
                "interpretation": (
                    "Exploratory candidate found; see the independent exact "
                    "certificate. The bounded search is not a proof."
                ),
            }
    return {
        "seed": SEED,
        "sample_size": SAMPLE_SIZE,
        "trial_of_first_witness": None,
        "witness": None,
        "interpretation": (
            "No witness found in this bounded search; this is not a proof."
        ),
    }


if __name__ == "__main__":
    print(verify())
