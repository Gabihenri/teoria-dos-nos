#!/usr/bin/env python3
"""Stage 489: depth-two Artin rewrite neighborhood and cyclic frontier-state peak."""
from __future__ import annotations
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = (
    (0, 1), (1, 1), (2, -1), (1, 1),
    (0, 1), (0, 1), (2, 1), (1, -1),
    (0, -1), (0, 1), (1, -1), (0, 1),
    (2, 1), (0, 1), (1, 1), (0, -1),
)
N = 4
MAX_WORD_LENGTH = 18
DEPTH = 2


def canonical(labels):
    renumber, out = {}, []
    for x in labels:
        if x not in renumber:
            renumber[x] = len(renumber)
        out.append(renumber[x])
    return tuple(out)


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


def layer_counts(word):
    states = {tuple(range(N)) + tuple(range(N))}
    counts = [1]
    for generator, _sign in word:
        nxt = set()
        for state in states:
            for smoothing in ("I", "E"):
                nxt.add(transition(state, generator, smoothing))
        states = nxt
        counts.append(len(states))
    return counts


def cyclic_peaks(word):
    return [
        max(layer_counts(word[i:] + word[:i]))
        for i in range(len(word))
    ]


def neighbors(word):
    word = tuple(word)
    out = set()
    length = len(word)

    # Free cancellation.
    for p in range(length - 1):
        a, b = word[p], word[p + 1]
        if a[0] == b[0] and a[1] == -b[1]:
            out.add(word[:p] + word[p + 2:])

    # Free insertion, under the explicit length ceiling.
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


def reduce_free(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def substitute(word, images):
    out = []
    for letter in word:
        image = images[abs(letter) - 1]
        if letter < 0:
            image = tuple(-x for x in reversed(image))
        out.extend(image)
    return reduce_free(out)


def compose(first, second):
    return tuple(substitute(image, first) for image in second)


def generator_automorphism(index, sign):
    images = [(k + 1,) for k in range(N)]
    i = index + 1
    if sign == 1:
        images[index] = (i, i + 1, -i)
        images[index + 1] = (i,)
    else:
        images[index] = (i + 1,)
        images[index + 1] = (-(i + 1), i, i + 1)
    return tuple(images)


def artin_action(word):
    current = tuple((k + 1,) for k in range(N))
    for index, sign in word:
        current = compose(current, generator_automorphism(index, sign))
    return current


def main():
    seen = {BASE}
    frontier = {BASE}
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

    signature = artin_action(BASE)
    assert all(artin_action(word) == signature for word in seen)

    word_lengths = Counter(map(len, seen))
    total_cuts = 0
    per_word_peaks = []
    global_cut_peak_histogram = Counter()
    for word in seen:
        peaks = cyclic_peaks(word)
        total_cuts += len(peaks)
        per_word_peaks.append(max(peaks))
        global_cut_peak_histogram.update(peaks)

    assert len(seen) == 454
    assert new_by_layer == [90, 363]
    assert directed_edges == 896
    assert total_cuts == 7992
    assert set(per_word_peaks) == {14}
    assert set(global_cut_peak_histogram) == {14}

    payload = {
        "stage": 489,
        "status": "depth_two_local_rewrite_state_peak_audit_passed",
        "strands": N,
        "base_word_length": len(BASE),
        "depth": DEPTH,
        "maximum_intermediate_word_length": MAX_WORD_LENGTH,
        "distinct_words_including_root": len(seen),
        "new_words_by_bfs_layer": new_by_layer,
        "directed_neighbor_edges_generated": directed_edges,
        "word_length_histogram": {str(k): word_lengths[k] for k in sorted(word_lengths)},
        "cyclic_cuts_profiled": total_cuts,
        "per_word_best_cyclic_peak_histogram": {"14": len(per_word_peaks)},
        "all_cyclic_cut_peak_histogram": {str(k): v for k, v in sorted(global_cut_peak_histogram.items())},
        "all_words_match_base_under_faithful_artin_action": True,
        "checks": {
            "exact_word_count": len(seen) == 454,
            "layer_counts": new_by_layer == [90, 363],
            "all_edges_preserve_braid_by_presentation_relations": True,
            "all_words_have_same_artin_action": True,
            "every_word_has_a_cyclic_cut_peak_of_14": set(per_word_peaks) == {14},
            "every_cyclic_cut_has_peak_14": set(global_cut_peak_histogram) == {14},
        },
        "interpretation": (
            "No word in this depth-two local presentation neighborhood, under the "
            "length-18 ceiling, reduces the maximum live-state count below 14, even "
            "after optimizing over all cyclic cuts. This is finite evidence only."
        ),
        "limitations": [
            "The search is centered at one 16-letter witness, not at every conjugate root.",
            "BFS depth is limited to two and intermediate word length to 18.",
            "Only the combinatorial live-state component is evaluated; Laurent support and coefficient metrics are not recomputed.",
            "No Markov stabilization or destabilization moves are included.",
        ],
    }
    out = ROOT / "certificados/borromean_stage489_local_rewrite_state_peak.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
    print("Stage 489: PASS")


if __name__ == "__main__":
    main()
