#!/usr/bin/env python3
"""Stage 493: five-strand Catalan/Temperley-Lieb saturation and one Markov stabilization."""
from __future__ import annotations
import itertools
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = 5
DEPTH = 10
BASE_FOUR_STRAND = (0, 1, 2, 1, 0, 0, 2, 1, 0, 0, 1, 0, 2, 0, 1, 0)


def noncrossing_pairings(points):
    points = tuple(points)
    if not points:
        yield ()
        return
    first = points[0]
    for j in range(1, len(points), 2):
        for left in noncrossing_pairings(points[1:j]):
            for right in noncrossing_pairings(points[j + 1:]):
                yield ((first, points[j]),) + left + right


def canonical(labels):
    renumber, out = {}, []
    for x in labels:
        if x not in renumber:
            renumber[x] = len(renumber)
        out.append(renumber[x])
    return tuple(out)


def build_temperley_lieb(n):
    def internal_index(pos):
        return pos if pos < n else n + (2 * n - 1 - pos)

    pairings = list(noncrossing_pairings(range(2 * n)))
    partitions = []
    for pairs in pairings:
        labels = [None] * (2 * n)
        for k, (a, b) in enumerate(pairs):
            labels[internal_index(a)] = labels[internal_index(b)] = k
        partitions.append(canonical(labels))
    state_id = {p: i for i, p in enumerate(partitions)}
    assert len(state_id) == len(pairings)

    def transition(partition, generator):
        parent = list(range(3 * n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            a, b = find(a), find(b)
            if a != b:
                parent[b] = a

        for a in range(2 * n):
            for b in range(a):
                if partition[a] == partition[b]:
                    union(a, b)
        i = generator
        for k in range(n):
            if k not in (i, i + 1):
                union(n + k, 2 * n + k)
        union(n + i, n + i + 1)
        union(2 * n + i, 2 * n + i + 1)

        live = {find(k) for k in range(n)}
        live.update(find(2 * n + k) for k in range(n))
        all_roots = {find(k) for k in range(3 * n)}
        loops = len(all_roots - live)
        result = canonical([find(k) for k in range(n)] +
                           [find(2 * n + k) for k in range(n)])
        return state_id[result], loops

    table = [[transition(partition, g) for partition in partitions]
             for g in range(n - 1)]
    initial_partition = canonical(list(range(n)) + list(range(n)))
    initial = state_id[initial_partition]
    return pairings, partitions, table, initial


def step(subset, generator, table):
    return frozenset(set(subset) | {table[generator][s][0] for s in subset})


def main():
    pairings, partitions, table, initial = build_temperley_lieb(N)
    state_count = len(pairings)
    assert state_count == 42  # Catalan C_5.

    # Check the local Temperley-Lieb relations on every state.
    for i in range(N - 1):
        for s in range(state_count):
            once, loops_once = table[i][s]
            twice, loops_twice = table[i][once]
            assert twice == once and loops_twice == loops_once + 1
    for i in range(N - 2):
        for s in range(state_count):
            a, la = table[i][s]
            b, lb = table[i + 1][a]
            c, lc = table[i][b]
            assert c == table[i][s][0] and la + lb + lc == table[i][s][1]
    for s in range(state_count):
        a, la = table[0][s]
        b, lb = table[2][a]
        c, lc = table[2][s]
        d, ld = table[0][c]
        assert b == d and la + lb == lc + ld

    layers = [{frozenset({initial})}]
    for _ in range(DEPTH):
        following = set()
        for subset in layers[-1]:
            for generator in range(N - 1):
                following.add(step(subset, generator, table))
        layers.append(following)

    subset_counts = [len(layer) for layer in layers]
    max_sizes = [max(map(len, layer)) for layer in layers]
    full = frozenset(range(state_count))
    first_full_depth = next((d for d, layer in enumerate(layers)
                             if full in layer), None)
    assert subset_counts == [1, 4, 13, 28, 48, 70, 90, 105, 114, 118, 119]
    assert max_sizes == [1, 2, 4, 8, 16, 24, 33, 36, 40, 41, 42]
    assert first_full_depth == 10

    shortest_patterns = []
    for pattern in itertools.product(range(N - 1), repeat=DEPTH):
        subset = frozenset({initial})
        for generator in pattern:
            subset = step(subset, generator, table)
        if subset == full:
            shortest_patterns.append(pattern)
    assert len(shortest_patterns) == 768

    # The four-strand witness embedded in five strands, followed by sigma_4.
    stabilized_word = BASE_FOUR_STRAND + (N - 2,)
    stabilized_counts = [1]
    subset = frozenset({initial})
    for generator in stabilized_word:
        subset = step(subset, generator, table)
        stabilized_counts.append(len(subset))
    assert stabilized_counts[-1] == 28
    stabilized_cyclic_peaks = []
    stabilized_cyclic_layer_counts = []
    for cut in range(len(stabilized_word)):
        rotated = stabilized_word[cut:] + stabilized_word[:cut]
        counts = [1]
        subset = frozenset({initial})
        for generator in rotated:
            subset = step(subset, generator, table)
            counts.append(len(subset))
        stabilized_cyclic_layer_counts.append(counts)
        stabilized_cyclic_peaks.append(max(counts))
    cyclic_peak_histogram = Counter(stabilized_cyclic_peaks)
    assert cyclic_peak_histogram == Counter({28: 7, 37: 3, 41: 2, 42: 5})
    assert max(stabilized_cyclic_peaks) == 42

    payload = {
        "stage": 493,
        "status": "five_strand_catalan_saturation_threshold_proved",
        "strands": N,
        "catalan_state_count": state_count,
        "initial_vertical_state_id": initial + 1,
        "temperley_lieb_relations_verified_on_all_states": True,
        "reachable_subset_automaton": {
            "distinct_subset_states_by_exact_depth_0_to_10": subset_counts,
            "maximum_live_pairings_by_depth": max_sizes,
            "first_depth_reaching_all_42_states": first_full_depth,
            "full_state_set_absent_at_all_depths_below_10": True,
            "number_of_minimal_generator_index_patterns": len(shortest_patterns),
            "minimal_patterns": [[g + 1 for g in p] for p in shortest_patterns]
        },
        "markov_stabilization_probe": {
            "four_strand_base_generator_indices_1_based": [g + 1 for g in BASE_FOUR_STRAND],
            "positive_stabilization_appended_generator": N - 1,
            "five_strand_word_length": len(stabilized_word),
            "live_pairing_counts_after_each_crossing": stabilized_counts,
            "final_live_pairings_in_written_representative": stabilized_counts[-1],
            "written_representative_layer_counts": stabilized_counts,
            "cyclic_cut_peak_histogram": {str(k): v for k, v in sorted(cyclic_peak_histogram.items())},
            "cyclic_cut_peak_by_cut_index_0_based": stabilized_cyclic_peaks,
            "maximum_over_all_17_cyclic_cuts": max(stabilized_cyclic_peaks),
            "five_strand_ceiling": state_count,
            "interpretation": "The written beta sigma_4 representative ends at 28 live states, but the maximum across its 17 cyclic cuts is 42; five cyclic cuts saturate the full five-strand Catalan state space."
        },
        "conclusion": [
            "The five-strand planar bracket frontier has exactly C_5=42 noncrossing pairing states.",
            "At least 10 generator letters are necessary to reach all 42 connectivity states from the vertical identity state.",
            "The lower bound is sharp: exactly 768 generator-index sequences of length 10 reach all 42 states.",
            "For the written positive Markov stabilization beta sigma_4, the final layer has 28 live states, while five of its 17 cyclic cuts reach all 42 five-strand states."
        ],
        "scope_limitations": [
            "The minimality theorem concerns connectivity reachability, not nonzero Laurent coefficients for all sign assignments.",
            "The Markov probe tests one stabilization placement and sign only.",
            "No global minimum over all Markov-equivalent braid presentations is established."
        ],
        "verifier": "scripts/borromean_stage493_five_strand_catalan_saturation.py"
    }
    out = ROOT / "certificados/borromean_stage493_five_strand_catalan_saturation.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print("subset counts:", subset_counts)
    print("max state sizes:", max_sizes)
    print("minimal patterns:", len(shortest_patterns))
    print("Markov stabilized peak:", stabilized_counts[-1])
    print("Stage 493: PASS")


if __name__ == "__main__":
    main()
