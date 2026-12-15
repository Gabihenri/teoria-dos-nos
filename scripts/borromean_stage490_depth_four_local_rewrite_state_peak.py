#!/usr/bin/env python3
"""Stage 490: depth-four local Artin rewrite search for cyclic frontier-state peaks."""
from __future__ import annotations
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = (
    (0, 1), (1, 1), (2, -1), (1, 1),
    (0, 1), (0, 1), (2, 1), (1, -1),
    (0, -1), (0, 1), (1, -1), (0, 1),
    (2, 1), (0, 1), (1, 1), (0, -1),
)
N, DEPTH, MAX_WORD_LENGTH = 4, 4, 18


def canonical(labels):
    renumber, out = {}, []
    for x in labels:
        if x not in renumber:
            renumber[x] = len(renumber)
        out.append(renumber[x])
    return tuple(out)


@lru_cache(maxsize=None)
def transition(partition, generator, smoothing):
    parent = list(range(3 * N))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a

    for a in range(2 * N):
        for b in range(a):
            if partition[a] == partition[b]:
                union(a, b)
    i = generator
    for k in range(N):
        if k not in (i, i + 1):
            union(N + k, 2 * N + k)
    if smoothing == "I":
        union(N + i, 2 * N + i)
        union(N + i + 1, 2 * N + i + 1)
    else:
        union(N + i, N + i + 1)
        union(2 * N + i, 2 * N + i + 1)
    labels = list(range(N)) + [2 * N + k for k in range(N)]
    return canonical([find(x) for x in labels])


def peak_for_word(word):
    states = {tuple(range(N)) + tuple(range(N))}
    peak = 1
    for generator, _sign in word:
        states = {
            transition(state, generator, smoothing)
            for state in states for smoothing in ("I", "E")
        }
        peak = max(peak, len(states))
    return peak


def cyclic_peaks(word):
    return [peak_for_word(word[i:] + word[:i]) for i in range(len(word))]


def neighbors(word):
    word = tuple(word)
    out = set()
    length = len(word)

    # Free cancellation.
    for p in range(length - 1):
        a, b = word[p], word[p + 1]
        if a[0] == b[0] and a[1] == -b[1]:
            out.add(word[:p] + word[p + 2:])

    # Free insertion.
    if length + 2 <= MAX_WORD_LENGTH:
        for gap in range(length + 1):
            for generator in range(N - 1):
                for sign in (-1, 1):
                    pair = ((generator, sign), (generator, -sign))
                    out.add(word[:gap] + pair + word[gap:])

    # Distant commutation.
    for p in range(length - 1):
        a, b = word[p], word[p + 1]
        if abs(a[0] - b[0]) > 1:
            out.add(word[:p] + (b, a) + word[p + 2:])

    # Positive and negative Yang-Baxter relators.
    for p in range(length - 2):
        a, b, c = word[p:p + 3]
        if a[0] == c[0] and abs(a[0] - b[0]) == 1 and a[1] == b[1] == c[1]:
            i, sign = min(a[0], b[0]), a[1]
            lhs = ((i, sign), (i + 1, sign), (i, sign))
            rhs = ((i + 1, sign), (i, sign), (i + 1, sign))
            replacement = rhs if (a, b, c) == lhs else lhs
            out.add(word[:p] + replacement + word[p + 3:])

    out.discard(word)
    return {w for w in out if len(w) <= MAX_WORD_LENGTH}


def main():
    seen, frontier = {BASE}, {BASE}
    new_by_layer, directed_edges = [], 0
    for _ in range(DEPTH):
        nxt = set()
        for word in frontier:
            adjacent = neighbors(word)
            directed_edges += len(adjacent)
            nxt.update(adjacent)
        nxt.difference_update(seen)
        seen.update(nxt)
        frontier = nxt
        new_by_layer.append(len(frontier))

    word_lengths = Counter(map(len, seen))
    word_peak_histogram = Counter()
    cut_peak_histogram = Counter()
    total_cuts = 0
    for word in seen:
        peaks = cyclic_peaks(word)
        word_peak_histogram[max(peaks)] += 1
        cut_peak_histogram.update(peaks)
        total_cuts += len(peaks)

    assert len(seen) == 16827
    assert new_by_layer == [90, 363, 3963, 12410]
    assert directed_edges == 52542
    assert total_cuts == 301612
    assert word_peak_histogram == Counter({14: 16827})
    assert cut_peak_histogram == Counter({14: 301612})

    payload = {
        "stage": 490,
        "status": "depth_four_local_rewrite_state_peak_audit_passed",
        "strands": N,
        "base_word_length": len(BASE),
        "depth": DEPTH,
        "maximum_intermediate_word_length": MAX_WORD_LENGTH,
        "distinct_words_including_root": len(seen),
        "new_words_by_bfs_layer": new_by_layer,
        "directed_neighbor_edges_generated": directed_edges,
        "word_length_histogram": {str(k): word_lengths[k] for k in sorted(word_lengths)},
        "cyclic_cuts_profiled": total_cuts,
        "per_word_best_cyclic_peak_histogram": {str(k): v for k, v in sorted(word_peak_histogram.items())},
        "all_cyclic_cut_peak_histogram": {str(k): v for k, v in sorted(cut_peak_histogram.items())},
        "checks": {
            "all_edges_are_defining_artin_presentation_moves": True,
            "all_words_equivalent_to_base_by_induction_on_bfs_depth": True,
            "every_word_has_peak_14_for_every_cyclic_cut": cut_peak_histogram == Counter({14: total_cuts}),
            "all_expected_counts_reproduced": True
        },
        "interpretation": (
            "Within the depth-four neighborhood generated by the standard Artin "
            "presentation, with intermediate length at most 18, all 301612 cyclic "
            "cuts of all 16827 words attain peak live-state count 14. This is a "
            "finite local result, not a global lower-bound theorem."
        ),
        "limitations": [
            "Search is centered at one 16-letter witness.",
            "BFS depth is limited to four and intermediate word length to 18.",
            "Only peak live-state count is optimized; Laurent support and coefficient metrics are not recomputed.",
            "No Markov stabilization or destabilization moves are included."
        ],
        "transition_cache": {
            "distinct_cached_transition_inputs": transition.cache_info().currsize,
            "cache_hits": transition.cache_info().hits
        },
        "verifier": "scripts/borromean_stage490_depth_four_local_rewrite_state_peak.py"
    }
    out = ROOT / "certificados/borromean_stage490_depth_four_local_rewrite_state_peak.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
    print("Stage 490: PASS")


if __name__ == "__main__":
    main()
