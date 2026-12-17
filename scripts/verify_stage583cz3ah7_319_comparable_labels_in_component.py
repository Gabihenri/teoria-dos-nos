#!/usr/bin/env python3
"""AH.7.319: deterministic search for comparable distinct residual labels in one component.

The search is exploratory; only a returned full certificate establishes a witness.
"""
from collections import defaultdict, Counter
from itertools import combinations
import random

M = 10
U = (1 << M) - 1
SEED = 7319
SAMPLE_SIZE = 5000


def components(vertices, edges):
    adj = {v: [] for v in vertices}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    unseen = set(vertices)
    result = []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        stack = [root]
        comp = []
        while stack:
            v = stack.pop()
            comp.append(v)
            for w in adj[v]:
                if w in unseen:
                    unseen.remove(w)
                    stack.append(w)
        result.append(tuple(sorted(comp)))
    return tuple(sorted(result))


def analyze(g):
    unions = [0] * (1 << M)
    for s in range(1, 1 << M):
        bit = s & -s
        unions[s] = unions[s ^ bit] | g[bit.bit_length() - 1]
    if unions[-1] != U:
        return None

    overlap = []
    has_c4 = False
    for i, j in combinations(range(M), 2):
        inter = g[i] & g[j]
        if inter:
            overlap.append((i, j))
        if inter.bit_count() >= 2:
            has_c4 = True
    if not has_c4 or len(components(range(M), overlap)) != 1:
        return None

    fibres = defaultdict(list)
    for s, z in enumerate(unions):
        fibres[z].append(s)

    found = []
    for y, reps in fibres.items():
        if len(reps) != 2:
            continue
        diff = reps[0] ^ reps[1]
        if diff & (diff - 1):
            continue
        toggle = diff.bit_length() - 1
        internal = reps[0] | reps[1]
        external = [i for i in range(M) if not (internal >> i) & 1]
        residual_to_slices = defaultdict(list)
        for choice in range(1 << len(external)):
            selected = residual = 0
            for bit, idx in enumerate(external):
                if choice & (1 << bit):
                    selected |= 1 << idx
                    residual |= g[idx] & ~y
            residual_to_slices[residual].append(selected)

        for z in fibres:
            if (z & y) != y:
                continue
            candidates = residual_to_slices.get(z & ~y, ())
            if len(candidates) != 1:
                continue
            ext = candidates[0]
            covers = [
                k for k in range(1 << M)
                if not (k & ~internal) and unions[k | ext] == z
            ]
            cover_set = set(covers)
            essential = [
                k for k in covers
                if (k & (1 << toggle))
                and (k ^ (1 << toggle)) not in cover_set
            ]
            if not essential:
                continue
            edges = [
                (a, b) for a, b in combinations(essential, 2)
                if (a ^ b).bit_count() == 1
            ]
            comps = components(essential, edges)
            labels = {
                k: z & ~unions[(k ^ (1 << toggle)) | ext]
                for k in essential
            }
            for comp in comps:
                for a, b in combinations(comp, 2):
                    x, ylab = labels[a], labels[b]
                    if x != ylab and ((x & ylab) == x or (x & ylab) == ylab):
                        found.append({
                            "generators": list(g), "lower_union": y,
                            "upper_union": z, "toggle_index_zero_based": toggle,
                            "internal_mask": internal, "external_slice": ext,
                            "essential_vertices": sorted(essential),
                            "edges": [list(e) for e in sorted(edges)],
                            "components": [list(c) for c in comps],
                            "residual_labels": labels,
                            "same_component_comparable_pair": [a, b],
                            "component": list(comp),
                        })
                        return found[0]
    return None


def verify():
    rng = random.Random(SEED)
    admissible = 0
    incidence_count = 0
    max_components = 0
    max_distinct_labels = 0
    chain_witness = None
    for _ in range(SAMPLE_SIZE):
        g = tuple(rng.randint(1, U) for _ in range(M))
        result = analyze(g)
        if result is not None:
            chain_witness = result
            break
        # Count families meeting only the broad admissibility filter separately.
        union_all = 0
        for x in g:
            union_all |= x
        if union_all != U:
            continue
        overlap = [(i, j) for i, j in combinations(range(M), 2) if g[i] & g[j]]
        if len(components(range(M), overlap)) == M - 1:
            continue
        if not any((g[i] & g[j]).bit_count() >= 2 for i, j in combinations(range(M), 2)):
            continue
        admissible += 1

    return {
        "seed": SEED, "sample_size": SAMPLE_SIZE,
        "admissible_count_before_first_witness": admissible,
        "same_component_comparable_label_witness": chain_witness,
        "interpretation": (
            "A concrete same-component comparable-label witness was found."
            if chain_witness else
            "No witness was found in this bounded randomized search; this is not a proof."
        ),
    }


if __name__ == "__main__":
    print(verify())
