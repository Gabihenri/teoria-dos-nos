#!/usr/bin/env python3
"""Independent full verifier for the Stage 486 four-strand shard-0 certificate.

This file deliberately imports no project module. It independently implements:
Artin's action on F_4, bounded Artin-presentation BFS, and exact sparse
Laurent frontier DP for the Kauffman bracket of a closed braid.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import time
from functools import lru_cache
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage470_adversarial_laurent_search.json"
OUT = ROOT / "certificados/borromean_stage487_auditoria_independente_integral_stage486_shard0.json"
N, SHARD_INDEX, SHARD_COUNT, DEPTH, WORD_CAP = 4, 0, 64, 2, 8
EXPECTED = {
    "raw_words": 1555, "elements": 469, "roots": 8,
    "layer1": 179, "layer2": 3566, "endpoints": 3745, "edges": 6540,
    "cyclic_classes": 3753, "rotations": 116864,
    "representative_sha256": "53286ccebfba80859ba4b4b3a65e9fddd5e8d1627c10708394c1ff68438d53e1",
    "profile": [66, 7, 5, 14],
}

def reduce_free(word):
    stack = []
    for x in word:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    return tuple(stack)

def substitute_free(word, images):
    out = []
    for letter in word:
        image = images[abs(letter) - 1]
        if letter < 0:
            image = tuple(-x for x in reversed(image))
        out.extend(image)
    return reduce_free(out)

def compose_auto(first, second):
    return tuple(substitute_free(image, first) for image in second)

def generator_auto(strands, index, sign):
    images = [(k + 1,) for k in range(strands)]
    i = index + 1
    if sign == 1:
        images[index] = (i, i + 1, -i)
        images[index + 1] = (i,)
    else:
        images[index] = (i + 1,)
        images[index + 1] = (-(i + 1), i, i + 1)
    return tuple(images)

@lru_cache(maxsize=None)
def artin(strands, word):
    current = tuple((k + 1,) for k in range(strands))
    for index, sign in word:
        current = compose_auto(current, generator_auto(strands, index, sign))
    return current

def words_through_length(strands, maximum):
    alphabet = [(i, sign) for i in range(strands - 1) for sign in (-1, 1)]
    yield ()
    for length in range(1, maximum + 1):
        yield from itertools.product(alphabet, repeat=length)

def inverse_braid(word):
    return tuple((g, -s) for g, s in reversed(word))

def representative_digest(words):
    encoded = json.dumps(
        [[list(letter) for letter in word] for word in words],
        separators=(",", ":"), ensure_ascii=True
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()

def enumerate_roots():
    raw = 0
    representatives = {}
    for word in words_through_length(N, 4):
        raw += 1
        representatives.setdefault(artin(N, word), word)
    ordered = sorted(representatives.values(), key=lambda w: (len(w), w))
    roots = [word for i, word in enumerate(ordered) if i % SHARD_COUNT == SHARD_INDEX]
    return raw, ordered, roots

def presentation_neighbors(word):
    word = tuple(word)
    out = set()
    length = len(word)

    # Free cancellation and insertion in arbitrary contexts.
    for p in range(length - 1):
        a, b = word[p:p + 2]
        if a[0] == b[0] and a[1] == -b[1]:
            out.add(word[:p] + word[p + 2:])
    if length + 2 <= WORD_CAP:
        for gap in range(length + 1):
            for i in range(N - 1):
                for sign in (-1, 1):
                    pair = ((i, sign), (i, -sign))
                    out.add(word[:gap] + pair + word[gap:])

    # Distant commutation with arbitrary signs.
    for p in range(length - 1):
        a, b = word[p:p + 2]
        if abs(a[0] - b[0]) > 1:
            out.add(word[:p] + (b, a) + word[p + 2:])

    # Positive and inverse Yang-Baxter relators in arbitrary contexts.
    for p in range(length - 2):
        a, b, c = word[p:p + 3]
        if a[0] == c[0] and abs(a[0] - b[0]) == 1 and a[1] == b[1] == c[1]:
            i, sign = min(a[0], b[0]), a[1]
            lhs = ((i, sign), (i + 1, sign), (i, sign))
            rhs = ((i + 1, sign), (i, sign), (i + 1, sign))
            out.add(word[:p] + (rhs if (a, b, c) == lhs else lhs) + word[p + 3:])

    out.discard(word)
    signature = artin(N, word)
    return sorted(
        (candidate for candidate in out
         if len(candidate) <= WORD_CAP and artin(N, candidate) == signature),
        key=lambda w: (len(w), w)
    )

def bounded_bfs(root):
    seen = {root}
    frontier = {root}
    edge_count = 0
    layer_sizes = []
    for _ in range(DEPTH):
        next_frontier = set()
        for word in sorted(frontier, key=lambda w: (len(w), w)):
            neighbors = presentation_neighbors(word)
            edge_count += len(neighbors)
            next_frontier.update(neighbors)
        next_frontier.difference_update(seen)
        seen.update(next_frontier)
        frontier = next_frontier
        layer_sizes.append(len(frontier))
    root_signature = artin(N, root)
    endpoints = sorted(seen - {root}, key=lambda w: (len(w), w))
    assert all(artin(N, word) == root_signature for word in endpoints)
    return endpoints, edge_count, layer_sizes

class DSU:
    def __init__(self, size):
        self.parent = list(range(size))
        self.rank = [0] * size
    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x
    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return
        if self.rank[a] < self.rank[b]:
            a, b = b, a
        self.parent[b] = a
        if self.rank[a] == self.rank[b]:
            self.rank[a] += 1

@lru_cache(maxsize=None)
def delta_power(k):
    if k < 0:
        raise ValueError("negative delta power")
    return {2 * k - 4 * j: ((-1) ** k) * comb(k, j)
            for j in range(k + 1) if comb(k, j)}

def add_shifted(destination, source, shift=0):
    for exponent, coefficient in source.items():
        key = exponent + shift
        value = destination.get(key, 0) + coefficient
        if value:
            destination[key] = value
        else:
            destination.pop(key, None)

def multiply_delta(polynomial, power):
    if power == 0:
        return polynomial.copy()
    delta = delta_power(power)
    result = {}
    for e, c in polynomial.items():
        for f, d in delta.items():
            key = e + f
            result[key] = result.get(key, 0) + c * d
    return {e: c for e, c in result.items() if c}

@lru_cache(maxsize=None)
def frontier_transition(partition, generator, smoothing):
    dsu = DSU(3 * N)
    for a in range(2 * N):
        for b in range(a):
            if partition[a] == partition[b]:
                dsu.union(a, b)
    i = generator
    for k in range(N):
        if k not in (i, i + 1):
            dsu.union(N + k, 2 * N + k)
    if smoothing == "I":
        dsu.union(N + i, 2 * N + i)
        dsu.union(N + i + 1, 2 * N + i + 1)
    else:
        dsu.union(N + i, N + i + 1)
        dsu.union(2 * N + i, 2 * N + i + 1)
    live = {dsu.find(k) for k in range(N)}
    live.update(dsu.find(2 * N + k) for k in range(N))
    all_components = {dsu.find(k) for k in range(3 * N)}
    closed = len(all_components - live)
    terminals = list(range(N)) + [2 * N + k for k in range(N)]
    roots = [dsu.find(k) for k in terminals]
    renumber, key = {}, []
    for root in roots:
        if root not in renumber:
            renumber[root] = len(renumber)
        key.append(renumber[root])
    return tuple(key), closed

def close_components(partition):
    dsu = DSU(2 * N)
    for a in range(2 * N):
        for b in range(a):
            if partition[a] == partition[b]:
                dsu.union(a, b)
    for k in range(N):
        dsu.union(k, N + k)
    return len({dsu.find(k) for k in range(2 * N)})

def exact_profile(word):
    states = {tuple(range(N)) + tuple(range(N)): {0: 1}}
    layers = []
    for generator, sign in word:
        choices = ((1, "I"), (-1, "E")) if sign == 1 else ((-1, "I"), (1, "E"))
        next_states = {}
        for partition, polynomial in states.items():
            for shift, smoothing in choices:
                key, closed = frontier_transition(partition, generator, smoothing)
                contribution = multiply_delta(polynomial, closed)
                add_shifted(next_states.setdefault(key, {}), contribution, shift)
        states = {key: value for key, value in next_states.items() if value}
        supports = [len(p) for p in states.values()]
        coefficients = [abs(c) for p in states.values() for c in p.values()]
        layers.append((
            sum(supports),
            max(supports, default=0),
            max((c.bit_length() for c in coefficients), default=0),
            len(states),
        ))
    bracket = {}
    for partition, polynomial in states.items():
        circles = close_components(partition)
        add_shifted(bracket, multiply_delta(polynomial, circles - 1))
    objective = (
        max(layer[0] for layer in layers),
        max(layer[1] for layer in layers),
        max(layer[2] for layer in layers),
        max(layer[3] for layer in layers),
    )
    return objective, bracket

def cyclic_key(word):
    return min(word[i:] + word[:i] for i in range(len(word)))

def candidate_key(objective, word, conjugator, shift):
    return (tuple(objective), len(word), len(conjugator), tuple(conjugator), shift)

def main():
    started = time.time()
    source = json.loads(SOURCE.read_text())
    witness = next(case for case in source["cases"] if int(case["strands"]) == N)
    base = tuple((int(g), int(s)) for g, s in witness["best_word"])

    raw, all_roots, roots = enumerate_roots()
    digest = representative_digest(roots)
    assert (raw, len(all_roots), len(roots), digest) == (
        EXPECTED["raw_words"], EXPECTED["elements"], EXPECTED["roots"],
        EXPECTED["representative_sha256"]
    )

    root_endpoints = []
    total_edges = total_endpoints = 0
    layer_totals = [0, 0]
    for root in roots:
        endpoints, edges, layers = bounded_bfs(root)
        root_endpoints.append(endpoints)
        total_edges += edges
        total_endpoints += len(endpoints)
        for i, count in enumerate(layers):
            layer_totals[i] += count
    assert total_edges == EXPECTED["edges"]
    assert total_endpoints == EXPECTED["endpoints"]
    assert layer_totals == [EXPECTED["layer1"], EXPECTED["layer2"]]

    base_objective, base_polynomial = exact_profile(base)
    profile_cache = {}
    dp_evaluations = 0
    cut_comparisons = 0
    root_results = []
    strict_improvements = 0

    def best_for_conjugator(conjugator):
        nonlocal dp_evaluations, cut_comparisons
        conjugator = tuple(conjugator)
        word = conjugator + base + inverse_braid(conjugator)
        key = cyclic_key(word)
        if key not in profile_cache:
            rotations = sorted({key[s:] + key[:s] for s in range(len(key))})
            by_rotation = {}
            for rotated in rotations:
                objective, polynomial = exact_profile(rotated)
                assert polynomial == base_polynomial, (
                    "closure bracket changed", conjugator, rotated
                )
                by_rotation[rotated] = objective
                dp_evaluations += 1
            profile_cache[key] = by_rotation
        by_rotation = profile_cache[key]
        best = None
        for shift in range(len(word)):
            rotated = word[shift:] + word[:shift]
            key_candidate = candidate_key(by_rotation[rotated], word, conjugator, shift)
            candidate = (key_candidate, by_rotation[rotated], shift)
            cut_comparisons += 1
            if best is None or candidate[0] < best[0]:
                best = candidate
        return best

    for index, (root, endpoints) in enumerate(zip(roots, root_endpoints)):
        baseline = best_for_conjugator(root)
        local_best = baseline
        for endpoint in endpoints:
            candidate = best_for_conjugator(endpoint)
            # Improvement is defined by the four-component profile only.
            # Word length and shift are deterministic tie-breakers, not
            # mathematical improvements of the objective.
            if tuple(candidate[1]) < tuple(local_best[1]):
                local_best = candidate
            elif tuple(candidate[1]) == tuple(local_best[1]) and candidate[0] < local_best[0]:
                local_best = candidate
        improved = tuple(local_best[1]) < tuple(baseline[1])
        strict_improvements += int(improved)
        root_results.append({
            "root_index": index,
            "endpoints": len(endpoints),
            "canonical_profile": list(baseline[1]),
            "bounded_best_profile": list(local_best[1]),
            "canonical_shift": baseline[2],
            "bounded_best_shift": local_best[2],
            "strict_improvement": improved,
        })
        print(
            f"ROOT {index + 1}/{len(roots)} endpoints={len(endpoints)} "
            f"classes={len(profile_cache)} rotations={dp_evaluations}",
            flush=True
        )

    # All cyclic classes are aperiodic in this finite set; this reconciles
    # candidate cut comparisons with the number of exact DP evaluations.
    distinct_rotations = sum(
        len({key[s:] + key[:s] for s in range(len(key))})
        for key in profile_cache
    )
    assert len(profile_cache) == EXPECTED["cyclic_classes"]
    assert distinct_rotations == EXPECTED["rotations"]
    assert dp_evaluations == EXPECTED["rotations"]
    assert cut_comparisons == EXPECTED["rotations"]
    assert strict_improvements == 0
    assert all(row["canonical_profile"] == EXPECTED["profile"] for row in root_results)
    assert all(row["bounded_best_profile"] == EXPECTED["profile"] for row in root_results)

    payload = {
        "stage": 487,
        "status": "independent_full_reproduction_of_stage486_shard0_passed",
        "method": "Standalone implementation: direct Artin action on F4, independently generated bounded Artin-presentation BFS, independent union-find frontier DP and exact sparse integer Laurent arithmetic.",
        "counts": {
            "raw_words_length_at_most_4": raw,
            "distinct_braid_elements": len(all_roots),
            "shard_roots": len(roots),
            "layer_1_new_states_summed_per_root": layer_totals[0],
            "layer_2_new_states_summed_per_root": layer_totals[1],
            "endpoints_summed_per_root": total_endpoints,
            "directed_edges": total_edges,
            "cyclic_conjugate_classes": len(profile_cache),
            "distinct_cyclic_rotations_profiled": dp_evaluations,
            "exact_closure_polynomial_matches": dp_evaluations,
            "base_polynomial_reference_evaluations_outside_cache": 1,
            "total_profile_calculations_including_reference": dp_evaluations + 1,
            "candidate_cut_comparisons": cut_comparisons,
            "roots_with_strict_improvement": strict_improvements,
        },
        "representative_sha256": digest,
        "base_profile_without_rotation": list(base_objective),
        "best_profile": EXPECTED["profile"],
        "per_root": root_results,
        "elapsed_seconds": round(time.time() - started, 3),
        "limitations": [
            "Only shard 0/64, four strands, BFS depth 2, intermediate word length at most 8.",
            "Does not close full braid-word equivalence classes, solve braid conjugacy, include Markov moves, or prove global optimality."
        ],
    }
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print(json.dumps(payload["counts"], sort_keys=True))
    print(f"Stage 487 independent audit: PASS; certificate={OUT.name}")

if __name__ == "__main__":
    main()
