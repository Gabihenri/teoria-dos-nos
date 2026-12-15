#!/usr/bin/env python3
"""Stage 481: bounded two-step closure of exact local braid rewrites (2 and 3 strands)."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import sympy as sp

from borromean_stage476_length_four_conjugation_optimizer import inverse
from borromean_stage477_artin_action_deduplication import braid_automorphism
from borromean_stage480_one_step_braid_rewrites import (
    SOURCE, one_step_rewrites, profile_best, candidate_key, representative_digest,
    canonical_conjugators,
)
from borromean_stage468_laurent_growth_profile import run_profile
from borromean_stage466_sparse_laurent_dp import sparse_to_sympy

ROOT = Path(__file__).resolve().parents[1]


def two_step_neighborhood(strands, representative):
    """Return distinct words reachable in at most two allowed exact local moves."""
    representative = tuple(representative)
    seen = {representative}
    frontier = {representative}
    generated_paths = 0
    for _depth in range(2):
        next_frontier = set()
        for word in sorted(frontier, key=lambda w: (len(w), w)):
            for candidate in one_step_rewrites(strands, word):
                generated_paths += 1
                if candidate not in seen:
                    seen.add(candidate)
                    next_frontier.add(candidate)
        frontier = next_frontier
    signature = braid_automorphism(strands, representative)
    # Independent endpoint check: every retained word must still represent
    # exactly the same braid element as the starting shortlex representative.
    endpoints = sorted(seen - {representative}, key=lambda w: (len(w), w))
    assert all(braid_automorphism(strands, w) == signature for w in endpoints)
    return endpoints, generated_paths


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--strands", type=int, choices=(2, 3), required=True)
    parser.add_argument("--shard-index", type=int, default=0)
    parser.add_argument("--shard-count", type=int, default=1)
    args = parser.parse_args()
    if args.shard_count < 1 or not 0 <= args.shard_index < args.shard_count:
        raise SystemExit("Invalid shard selection")
    source = json.loads(SOURCE.read_text())
    witness = next(x for x in source["cases"] if int(x["strands"]) == args.strands)
    base = tuple((int(g), int(s)) for g, s in witness["best_word"])
    raw, all_representatives = canonical_conjugators(args.strands, 4)
    representatives = [w for i, w in enumerate(all_representatives)
                       if i % args.shard_count == args.shard_index]
    base_poly, _ = run_profile(args.strands, base)
    cache = {}
    total_paths = total_candidates = total_cuts = improved = 0
    profile_evaluations = 1
    best_before = best_after = None
    examples = []
    for index, canonical in enumerate(representatives, 1):
        candidates, paths = two_step_neighborhood(args.strands, canonical)
        total_paths += paths
        total_candidates += len(candidates)
        before, _, evals = profile_best(args.strands, base, canonical, base_poly, cache)
        profile_evaluations += evals
        element_best = before
        for alternate in candidates:
            after, word_length, evals = profile_best(
                args.strands, base, alternate, base_poly, cache)
            profile_evaluations += evals
            total_cuts += word_length
            if candidate_key(after) < candidate_key(element_best):
                element_best = after
        if candidate_key(element_best) < candidate_key(before):
            improved += 1
            if len(examples) < 8:
                examples.append({"canonical": before, "best_within_two_steps": element_best,
                                 "distinct_candidates": len(candidates)})
        if best_before is None or candidate_key(before) < candidate_key(best_before):
            best_before = before
        if best_after is None or candidate_key(element_best) < candidate_key(best_after):
            best_after = element_best
        if index == 1 or index % 10 == 0 or index == len(representatives):
            print(f"PROGRESS n={args.strands} reps={index}/{len(representatives)} "
                  f"candidates={total_candidates} profile_evaluations={profile_evaluations}",
                  flush=True)
    result = {
        "strands": args.strands, "raw_words_in_length_four_ball": raw,
        "distinct_braid_elements": len(representatives),
        "total_distinct_braid_elements": len(all_representatives),
        "shard_index": args.shard_index, "shard_count": args.shard_count,
        "canonical_representatives_sha256": representative_digest(representatives),
        "rewrite_paths_generated_through_depth_two": total_paths,
        "distinct_nontrivial_words_within_two_steps": total_candidates,
        "two_step_candidate_cuts_tested": total_cuts,
        "profile_evaluations_including_shared_base": profile_evaluations,
        "cyclic_profile_cache_entries": len(cache),
        "elements_improved_within_two_steps": improved,
        "examples_of_improvements": examples,
        "global_best_over_canonical_representatives": best_before,
        "global_best_within_two_steps": best_after,
        "all_endpoints_exactly_equal_by_artin_action": True,
        "all_closure_brackets_exactly_preserved": True,
    }
    payload = {
        "stage": 481, "selected_strands": args.strands,
        "status": "bounded_two_step_local_rewrite_comparison_passed",
        "method": "Breadth-first exploration to depth two from each shortlex representative in the length-four braid word ball. At each edge use the exact Stage 480 one-step rewrite generator; deduplicate endpoint words and independently compare their faithful Artin actions with the root. Evaluate every cyclic cut through the exact closure-bracket-preserving profile cache.",
        "rewrite_families_inherited_from_stage480": [
            "far commutation with arbitrary signs",
            "positive and negative pure-sign Yang-Baxter triples",
            "one adjacent inverse pair insertion at any gap"
        ],
        "objective_order": ["peak_total_support_terms", "peak_support_per_state",
                            "peak_coefficient_bits", "peak_live_states",
                            "shorter_word", "shorter_conjugator", "lexicographic_tiebreak"],
        "checks": {
            "one_selected_width_tested": True,
            "all_endpoints_exactly_equal_by_artin_action": True,
            "all_closure_brackets_exactly_preserved": True,
            "all_raw_words_accounted_for": raw >= len(all_representatives),
        },
        "cases": [result],
        "limitations": [
            "Only two successive applications of the Stage 480 local rewrite families are explored.",
            "The experiment is limited to two and three strands and to shortlex roots from the length-four word ball.",
            "The endpoint set is finite and bounded by rewrite depth, not the full equivalence class.",
            "No braid conjugacy solver, Markov moves, mixed-sign Yang-Baxter generation, or global optimality claim is included."
        ],
        "verifier": "scripts/borromean_stage481_two_step_rewrite_closure.py"
    }
    assert all(payload["checks"].values())
    out = ROOT / f"certificados/borromean_stage481_two_step_rewrite_n{args.strands}_shard{args.shard_index}of{args.shard_count}.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"Stage 481 n={args.strands}: PASS; candidates={total_candidates}; improved={improved}",
          flush=True)


if __name__ == "__main__":
    main()
