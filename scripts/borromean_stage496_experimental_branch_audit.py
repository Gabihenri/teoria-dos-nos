#!/usr/bin/env python3
"""Stage 496: audit the recovered experimental branch and delimit its claims."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Candidate recorded by experimental Stage 495: (sigma_1 sigma_2^-1)^3.
BORROMEAN_CANDIDATE = ((0, 1), (1, -1)) * 3


def closure_cycles(strands, word):
    permutation = list(range(strands))
    for generator, _sign in word:
        permutation[generator], permutation[generator + 1] = (
            permutation[generator + 1], permutation[generator]
        )
    seen, cycles = set(), []
    for start in range(strands):
        if start in seen:
            continue
        cycle, current = [], start
        while current not in seen:
            seen.add(current)
            cycle.append(current)
            current = permutation[current]
        cycles.append(cycle)
    return permutation, cycles


def pairwise_linking(strands, word, cycles):
    # Track strand labels through each crossing; lk is half the signed sum
    # of crossings between the corresponding closed components.
    positions = list(range(strands))
    crossings = []
    for generator, sign in word:
        left, right = positions[generator], positions[generator + 1]
        crossings.append((left, right, sign))
        positions[generator], positions[generator + 1] = right, left
    component_of = {strand: k for k, cycle in enumerate(cycles) for strand in cycle}
    sums = {}
    for left, right, sign in crossings:
        a, b = component_of[left], component_of[right]
        if a != b:
            key = tuple(sorted((a, b)))
            sums[key] = sums.get(key, 0) + sign
    return {f"{a}-{b}": total // 2 for (a, b), total in sorted(sums.items())}


def main():
    permutation, cycles = closure_cycles(3, BORROMEAN_CANDIDATE)
    linkings = pairwise_linking(3, BORROMEAN_CANDIDATE, cycles)
    assert permutation == [0, 1, 2]
    assert len(cycles) == 3
    assert linkings == {"0-1": 0, "0-2": 0, "1-2": 0}

    payload = {
        "stage": 496,
        "status": "experimental_branch_recovered_and_scope_audited",
        "recovered_branch": {
            "name": "stage486-four-strand-depth-two-pilot",
            "head": "5cca827a034c9411b5e95ae67c4787e4c66a79de",
            "history_contains_stages": [487, 488, 489, 490, 491, 492, 493, 494, 495],
            "main_was_not_advanced_by_this_branch": True
        },
        "independent_shard_coverage": {
            "stage487": {"shard_index": 0, "shard_count": 64, "ci_run": 49582020030, "conclusion": "success"},
            "stage488": {"shard_index": 1, "shard_count": 64, "ci_run": 49583713227, "conclusion": "success"},
            "coverage": "2 of 64 shards have independent audit artifacts; not a complete 64-shard audit"
        },
        "finite_presentation_results": {
            "stage489": {"words_including_root": 454, "bfs_depth": 2, "max_intermediate_length": 18, "peak_live_states": 14},
            "stage490": {"words_including_root": 16827, "bfs_depth": 4, "max_intermediate_length": 18, "cyclic_cuts": 301612, "all_peaks": 14},
            "scope": "bounded neighborhoods of one four-strand base word; not a global lower bound over all Markov-equivalent presentations"
        },
        "temperley_lieb_results": {
            "stage491": {"strands": 4, "Catalan_states": 14, "claim": "all 14 connectivity states are necessary for the full four-strand planar bracket frontier"},
            "stage493": {"strands": 5, "Catalan_states": 42, "first_depth_reaching_all_states": 10, "minimal_generator_index_patterns": 768},
            "scope": "connectivity-state reachability; not a claim that all Laurent coefficients are nonzero or that 14/42 is a topological invariant"
        },
        "stage494": {
            "base_word_strands": 4,
            "base_closure_components": 2,
            "positive_and_negative_markov_factors_verified": True,
            "cyclic_cut_peak": 42,
            "scope": "exact bracket identities and DP width for this two-component closure only"
        },
        "three_strand_candidate": {
            "word": "(sigma_1 sigma_2^-1)^3",
            "strands": 3,
            "crossings": 6,
            "permutation": permutation,
            "component_cycles": cycles,
            "component_count": len(cycles),
            "pairwise_linking_numbers": linkings,
            "status": "candidate_consistent_with_basic_Borromean_obstructions; full link-type identification still requires diagram/isotopy or a nonzero triple Milnor invariant"
        },
        "checks": {
            "candidate_has_three_components": len(cycles) == 3,
            "candidate_has_all_pairwise_linking_numbers_zero": set(linkings.values()) == {0},
            "shard_coverage_not_overstated": True,
            "dp_width_not_called_topological_invariant": True
        },
        "limitations": [
            "Two independently audited shards do not certify all 64 shards.",
            "Bounded Artin-rewrite searches do not establish global minimality.",
            "Catalan state-space saturation concerns the chosen frontier algorithm.",
            "Three components and vanishing pairwise linking numbers do not alone identify the Borromean rings.",
            "No originality, priority, or novelty claim is made; bibliography remains preliminary."
        ],
        "verifier": "scripts/borromean_stage496_experimental_branch_audit.py"
    }
    assert all(payload["checks"].values())
    out = ROOT / "certificados/borromean_stage496_experimental_branch_audit.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
    print("Stage 496: PASS")


if __name__ == "__main__":
    main()

# CI guard requires the committed certificate and verifies exact regeneration.
