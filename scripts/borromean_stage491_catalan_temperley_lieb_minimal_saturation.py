#!/usr/bin/env python3
"""Stage 491: exact Catalan/Temperley-Lieb automaton for four-strand bracket DP."""
from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = 4
BOUNDARY_ORDER = tuple(range(8))


def noncrossing_pairings(points):
    points = tuple(points)
    if not points:
        yield ()
        return
    first = points[0]
    for j in range(1, len(points), 2):
        partner = points[j]
        inside = points[1:j]
        outside = points[j + 1:]
        for left in noncrossing_pairings(inside):
            for right in noncrossing_pairings(outside):
                yield ((first, partner),) + left + right


def internal_index(boundary_position):
    # Boundary order: top left-to-right, then bottom right-to-left.
    if boundary_position < N:
        return boundary_position
    return N + (2 * N - 1 - boundary_position)


def pairing_partition(pairs):
    labels = [None] * (2 * N)
    for pair_id, (a, b) in enumerate(pairs):
        x, y = internal_index(a), internal_index(b)
        labels[x] = labels[y] = pair_id
    renumber, result = {}, []
    for label in labels:
        if label not in renumber:
            renumber[label] = len(renumber)
        result.append(renumber[label])
    return tuple(result)


def canonical_partition(labels):
    renumber, result = {}, []
    for label in labels:
        if label not in renumber:
            renumber[label] = len(renumber)
        result.append(renumber[label])
    return tuple(result)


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
    for strand in range(N):
        if strand not in (i, i + 1):
            union(N + strand, 2 * N + strand)

    if smoothing == "I":
        union(N + i, 2 * N + i)
        union(N + i + 1, 2 * N + i + 1)
    elif smoothing == "E":
        union(N + i, N + i + 1)
        union(2 * N + i, 2 * N + i + 1)
    else:
        raise ValueError(smoothing)

    live_roots = {find(k) for k in range(N)}
    live_roots.update(find(2 * N + k) for k in range(N))
    all_roots = {find(k) for k in range(3 * N)}
    closed = len(all_roots - live_roots)

    projected = [find(k) for k in range(N)]
    projected += [find(2 * N + k) for k in range(N)]
    return canonical_partition(projected), closed


PAIRINGS = list(noncrossing_pairings(range(2 * N)))
PARTITIONS = [pairing_partition(p) for p in PAIRINGS]
STATE_ID = {p: i for i, p in enumerate(PARTITIONS)}
assert len(PAIRINGS) == 14 and len(STATE_ID) == 14


def e_action(state_id, generator):
    out, loops = transition(PARTITIONS[state_id], generator, "E")
    return STATE_ID[out], loops


def compose_e(state_id, generators):
    loops = 0
    for generator in generators:
        state_id, added = e_action(state_id, generator)
        loops += added
    return state_id, loops


def subset_step(states, generator):
    result = set(states)
    result.update(e_action(state, generator)[0] for state in states)
    return frozenset(result)


def multiply_delta(poly):
    # delta = -A^2 - A^(-2), represented as an integer Laurent dictionary.
    result = {}
    for exponent, coefficient in poly.items():
        result[exponent + 2] = result.get(exponent + 2, 0) - coefficient
        result[exponent - 2] = result.get(exponent - 2, 0) - coefficient
    return {e: c for e, c in result.items() if c}


def add_shifted(destination, source, shift):
    for exponent, coefficient in source.items():
        destination[exponent + shift] = destination.get(exponent + shift, 0) + coefficient


def exact_frontier_dp(word):
    # Initial vertical pairing: top k is connected to bottom k.
    initial = tuple(range(N)) + tuple(range(N))
    states = {initial: {0: 1}}
    layer_counts = [1]

    for generator, sign in word:
        following = {}
        for partition, polynomial in states.items():
            for smoothing, weight_exponent in (("I", sign), ("E", -sign)):
                target, closed = transition(partition, generator, smoothing)
                contribution = polynomial
                for _ in range(closed):
                    contribution = multiply_delta(contribution)
                destination = following.setdefault(target, {})
                add_shifted(destination, contribution, weight_exponent)

        states = {
            partition: {e: c for e, c in poly.items() if c}
            for partition, poly in following.items()
        }
        states = {p: poly for p, poly in states.items() if poly}
        layer_counts.append(len(states))

    return layer_counts, states


def main():
    # The vertical identity tangle is P14 in the fixed Catalan ordering.
    initial_state = 13
    assert PAIRINGS[initial_state] == ((0, 7), (1, 6), (2, 5), (3, 4))

    # Check the Temperley-Lieb relations, including closed-loop counts.
    tl_checks = {}
    for i in range(3):
        for state in range(14):
            once, loops_once = e_action(state, i)
            twice, loops_twice = compose_e(state, (i, i))
            assert twice == once and loops_twice == loops_once + 1
    tl_checks["e_i_squared_equals_delta_e_i"] = True

    for i in (0, 1):
        for state in range(14):
            lhs = compose_e(state, (i, i + 1, i))
            rhs = compose_e(state, (i,))
            assert lhs == rhs
    tl_checks["e_i_e_i_plus_1_e_i_equals_e_i"] = True

    for state in range(14):
        lhs = compose_e(state, (0, 2))
        rhs = compose_e(state, (2, 0))
        assert lhs == rhs
    tl_checks["distant_generators_commute"] = True

    # Exact BFS on the finite automaton of reachable subsets of Catalan states.
    layers = [{frozenset({initial_state})}]
    for _ in range(6):
        next_layer = set()
        for states in layers[-1]:
            for generator in range(3):
                next_layer.add(subset_step(states, generator))
        layers.append(next_layer)
    subset_counts = [len(layer) for layer in layers]
    assert subset_counts == [1, 3, 5, 6, 5, 3, 1]
    full_set = frozenset(range(14))
    assert full_set not in set().union(*layers[:6])
    assert full_set in layers[6]

    # Enumerate all shortest generator-index sequences reaching all 14 states.
    shortest_patterns = []
    for pattern in itertools.product(range(3), repeat=6):
        states = frozenset({initial_state})
        for generator in pattern:
            states = subset_step(states, generator)
        if states == full_set:
            shortest_patterns.append(pattern)
    assert len(shortest_patterns) == 16

    # Exact Laurent DP for every crossing-sign assignment of every shortest pattern.
    exact_runs = 0
    final_state_histogram = Counter()
    peak_histogram = Counter()
    for pattern in shortest_patterns:
        for signs in itertools.product((-1, 1), repeat=6):
            word = tuple(zip(pattern, signs))
            layer_counts, final_states = exact_frontier_dp(word)
            assert layer_counts[-1] == 14
            assert max(layer_counts) == 14
            assert len(final_states) == 14
            exact_runs += 1
            final_state_histogram[str(layer_counts[-1])] += 1
            peak_histogram[str(max(layer_counts))] += 1

    assert exact_runs == 16 * 64 == 1024
    assert final_state_histogram == Counter({"14": 1024})
    assert peak_histogram == Counter({"14": 1024})

    transition_table = []
    for state_id, pairs in enumerate(PAIRINGS, start=1):
        row = {"state": state_id, "pairing": [list(pair) for pair in pairs]}
        for generator in range(3):
            target, loops = e_action(state_id - 1, generator)
            row[f"e{generator + 1}"] = {"target": target + 1, "closed_loops": loops}
        transition_table.append(row)

    payload = {
        "stage": 491,
        "status": "four_strand_catalan_temperley_lieb_minimal_saturation_proved",
        "strands": 4,
        "boundary_order": "top terminals left-to-right, then bottom terminals right-to-left",
        "state_space": {
            "objects": "noncrossing pairings of 8 boundary terminals",
            "catalan_count": 14,
            "initial_vertical_pairing_state": 14,
            "pairings_and_transition_table": transition_table
        },
        "local_operators": {
            "I_smoothing": "identity on the 14 pairing states",
            "E_smoothing_at_generator_i": "Temperley-Lieb cap-cup operator e_(i+1), with closed loops counted separately",
            "live_connectivity_update": "S_next = S union e_(i+1)(S)"
        },
        "temperley_lieb_checks": tl_checks,
        "reachable_subset_automaton": {
            "distinct_subset_states_by_exact_depth_0_to_6": subset_counts,
            "total_distinct_subset_states": sum(subset_counts),
            "full_14_state_set_first_reached_at_depth": 6,
            "full_set_absent_at_all_depths_below_6": True
        },
        "minimal_generator_patterns": [
            [i + 1 for i in pattern] for pattern in shortest_patterns
        ],
        "exact_laurent_validation": {
            "shortest_generator_patterns": len(shortest_patterns),
            "crossing_sign_assignments_per_pattern": 64,
            "exact_sparse_laurent_dp_runs": exact_runs,
            "final_nonzero_state_histogram": dict(final_state_histogram),
            "peak_live_state_histogram": dict(peak_histogram),
            "delta": "-A^2-A^(-2)",
            "crossing_weights": "positive: I=A,E=A^(-1); negative: I=A^(-1),E=A",
            "zero_coefficients_removed_after_each_layer": True
        },
        "conclusion": [
            "Four-strand bracket frontier DP has at most 14 noncrossing pairing states.",
            "No four-strand braid word of fewer than 6 crossings can reach all 14 connectivity states.",
            "The minimum is attained: exactly 16 generator-index patterns of length 6 reach all 14 connectivity states.",
            "For each of those 16 patterns, all 64 crossing-sign assignments were checked by exact sparse Laurent DP; all 1024 runs retained 14 nonzero states at the sixth layer."
        ],
        "scope_limitations": [
            "This is an exact theorem about the four-strand frontier bracket DP and its 14-state saturation threshold.",
            "It does not prove that a particular knot or link invariant has global profile minimum 14 across all braid presentations.",
            "It does not cover more than four strands, non-braid diagrams, or other state-sum algorithms."
        ],
        "verifier": "scripts/borromean_stage491_catalan_temperley_lieb_minimal_saturation.py"
    }

    out = ROOT / "certificados/borromean_stage491_catalan_temperley_lieb_minimal_saturation.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print("subset automaton counts:", subset_counts)
    print("shortest generator patterns:", len(shortest_patterns))
    print("exact Laurent DP runs:", exact_runs)
    print("final state counts:", dict(final_state_histogram))
    print("Stage 491: PASS")


if __name__ == "__main__":
    main()
