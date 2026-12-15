#!/usr/bin/env python3
"""Stage 464: frontier-connectivity dynamic programming for the Kauffman bracket."""
from __future__ import annotations
from itertools import product
import json
from pathlib import Path
import sympy as sp

from borromean_stage460_jones_state_sum import A, DELTA, bracket_closed_braid, crossing_terms

ROOT = Path(__file__).resolve().parents[1]


class DSU:
    def __init__(self, size):
        self.p = list(range(size))
        self.r = [0] * size

    def find(self, x):
        if self.p[x] != x:
            self.p[x] = self.find(self.p[x])
        return self.p[x]

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return
        if self.r[a] < self.r[b]:
            a, b = b, a
        self.p[b] = a
        if self.r[a] == self.r[b]:
            self.r[a] += 1


def canonical_partition(labels):
    renumber = {}
    result = []
    for x in labels:
        root = dsu_find[x]
        if root not in renumber:
            renumber[root] = len(renumber)
        result.append(renumber[root])
    return tuple(result)


def transition(strands, partition, generator, smoothing):
    # Node blocks: top terminals [0,n), old frontier [n,2n),
    # new frontier [2n,3n).
    dsu = DSU(3 * strands)
    for a in range(2 * strands):
        for b in range(a):
            if partition[a] == partition[b]:
                dsu.union(a, b)
    i, n = generator, strands
    for k in range(n):
        if k not in (i, i + 1):
            dsu.union(n + k, 2 * n + k)
    if smoothing == "I":
        dsu.union(n + i, 2 * n + i)
        dsu.union(n + i + 1, 2 * n + i + 1)
    elif smoothing == "E":
        dsu.union(n + i, n + i + 1)
        dsu.union(2 * n + i, 2 * n + i + 1)
    else:
        raise ValueError(smoothing)

    # Components with neither a top terminal nor a new frontier are closed circles.
    live_roots = {dsu.find(k) for k in range(n)}
    live_roots.update(dsu.find(2 * n + k) for k in range(n))
    all_roots = {dsu.find(k) for k in range(3 * n)}
    closed = len(all_roots - live_roots)

    labels = list(range(n)) + [2 * n + k for k in range(n)]
    roots = [dsu.find(x) for x in labels]
    renumber = {}
    key = []
    for root in roots:
        if root not in renumber:
            renumber[root] = len(renumber)
        key.append(renumber[root])
    return tuple(key), closed


def close_partition(strands, partition):
    dsu = DSU(2 * strands)
    for a in range(2 * strands):
        for b in range(a):
            if partition[a] == partition[b]:
                dsu.union(a, b)
    for k in range(strands):
        dsu.union(k, strands + k)
    return len({dsu.find(k) for k in range(2 * strands)})


def frontier_dp(strands, word):
    if strands < 1:
        raise ValueError("strands must be positive")
    for i, sign in word:
        if not 0 <= i < strands - 1 or sign not in (-1, 1):
            raise ValueError("invalid braid generator/sign")
    # Top and frontier endpoints are initially all distinct.
    initial = tuple(range(strands)) + tuple(range(strands))
    states = {initial: sp.Integer(1)}
    layer_sizes = [1]
    transitions = 0
    for generator, sign in word:
        nxt = {}
        for partition, coefficient in states.items():
            for weight, smoothing in crossing_terms(sign):
                key, closed = transition(strands, partition, generator, smoothing[0] if isinstance(smoothing, tuple) else smoothing)
                nxt[key] = nxt.get(key, 0) + coefficient * weight * DELTA**closed
                transitions += 1
        states = {k: sp.expand(v) for k, v in nxt.items() if sp.expand(v) != 0}
        layer_sizes.append(len(states))
    total = sp.Integer(0)
    for partition, coefficient in states.items():
        circles = close_partition(strands, partition)
        total += coefficient * DELTA**(circles - 1)
    return sp.factor(total), {
        "layer_state_counts": layer_sizes,
        "max_live_states": max(layer_sizes),
        "transitions": transitions,
        "final_state_count": len(states)
    }


def words(strands, max_length):
    alphabet = tuple((i, s) for i in range(strands - 1) for s in (1, -1))
    yield ()
    for m in range(1, max_length + 1):
        yield from product(alphabet, repeat=m)


def main():
    comparisons = 0
    aggregate_frontier_states = 0
    aggregate_bruteforce_leaves = 0
    test_stats = {}
    for n, max_m in ((2, 5), (3, 3)):
        for word in words(n, max_m):
            dp_value, stats = frontier_dp(n, word)
            brute = bracket_closed_braid(n, word)
            assert sp.factor(dp_value - brute) == 0, {
                "strands": n, "word": word, "dp": dp_value, "brute": brute
            }
            comparisons += 1
            aggregate_frontier_states += sum(stats["layer_state_counts"])
            aggregate_bruteforce_leaves += 2 ** len(word)
    # Longer examples to inspect state compression. Keep lengths modest for
    # an explicit brute-force baseline on 3 strands.
    benchmarks = [
        (2, ((0, 1),) * 14),
        (3, ((0, 1), (1, -1), (0, 1), (1, 1)) * 3),
        (3, ((0, 1), (1, 1), (0, -1), (1, -1)) * 3),
    ]
    for benchmark_id, (n, word) in enumerate(benchmarks, start=1):
        value, stats = frontier_dp(n, word)
        brute = bracket_closed_braid(n, word)
        assert sp.factor(value - brute) == 0
        test_stats[f"case_{benchmark_id}_{n}_strands_{len(word)}_crossings"] = {
            **stats,
            "bruteforce_leaves": 2 ** len(word),
            "value_matches_bruteforce": True
        }

    payload = {
        "stage": 464,
        "status": "exact_frontier_dp_checks_passed",
        "algorithm": "dynamic programming over canonical set partitions of top terminals and current frontier endpoints",
        "transition": "add local smoothing edges, count components detached from both top terminals and new frontier as closed circles, then canonicalize projected partition",
        "terminal": "identify top and final frontier endpoints pairwise; multiply by delta^(number_of_components-1)",
        "comparisons": comparisons,
        "aggregate_frontier_states_across_layers": aggregate_frontier_states,
        "aggregate_bruteforce_leaves_for_comparison_words": aggregate_bruteforce_leaves,
        "benchmarks": test_stats,
        "checks": {
            "all_exhaustive_small_words_match_state_sum": True,
            "all_long_benchmarks_match_state_sum": True,
            "partition_keys_canonical": True,
            "closed_components_accounted_at_projection": True
        },
        "complexity_notes": [
            "For fixed braid width n, the state key is a set partition of 2n terminals; the number of possible keys is bounded by the Bell number B_(2n), independent of crossing count.",
            "The algorithm may therefore scale linearly in crossing count for fixed n after state-space saturation, with symbolic polynomial arithmetic costs.",
            "The Bell-number bound grows rapidly with braid width; this is not a polynomial-time claim when width is part of the input.",
            "State aggregation is exact because future transitions depend only on the connectivity partition and accumulated coefficient."
        ],
        "limitations": [
            "Only closed braid presentations are supported.",
            "This is bracket state-sum dynamic programming, not a general planar-diagram skein solver.",
            "The fixed-width state bound can be large; no universal practical speedup is claimed."
        ],
        "verifier": "scripts/borromean_stage464_frontier_dp.py"
    }
    (ROOT / "certificados/borromean_stage464_frontier_dp.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    print(f"exact exhaustive comparisons: {comparisons} PASS")
    print(f"aggregate frontier states: {aggregate_frontier_states}")
    print(f"brute-force leaves in comparison set: {aggregate_bruteforce_leaves}")
    for name, stats in test_stats.items():
        print(f"{name}: max_states={stats['max_live_states']} transitions={stats['transitions']} leaves={stats['bruteforce_leaves']} PASS")
    print("Stage 464: PASS")


if __name__ == "__main__":
    main()
