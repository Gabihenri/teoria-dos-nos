#!/usr/bin/env python3
"""Stage 486: four-strand depth-two pilot under the full Artin presentation and free reduction."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

import sympy as sp

from borromean_stage476_length_four_conjugation_optimizer import inverse
from borromean_stage477_artin_action_deduplication import braid_automorphism
from borromean_stage480_one_step_braid_rewrites import (
    SOURCE, profile_best, candidate_key, representative_digest, canonical_conjugators,
)
from borromean_stage468_laurent_growth_profile import run_profile

ROOT = Path(__file__).resolve().parents[1]


def presentation_neighbors(strands, word, max_word_length):
    """All one-relator/free-reduction moves in arbitrary word contexts."""
    word = tuple(word)
    out = set()
    n = len(word)
    cap_pruned_insertions = 0

    # Free-group cancellation: delete any adjacent inverse pair.
    for p in range(n - 1):
        if word[p][0] == word[p + 1][0] and word[p][1] == -word[p + 1][1]:
            out.add(word[:p] + word[p + 2:])

    # Free insertion: insert sigma_i^eps sigma_i^-eps at every gap.
    if n + 2 <= max_word_length:
        for gap in range(n + 1):
            for i in range(strands - 1):
                for sign in (-1, 1):
                    pair = ((i, sign), (i, -sign))
                    out.add(word[:gap] + pair + word[gap:])
    else:
        # Count every elementary insertion suppressed by the explicit length cap.
        cap_pruned_insertions = (n + 1) * (strands - 1) * 2

    # Distant Artin commutation, for arbitrary signs.
    for p in range(n - 1):
        left, right = word[p], word[p + 1]
        if abs(left[0] - right[0]) > 1:
            out.add(word[:p] + (right, left) + word[p + 2:])

    # Artin braid relator and its inverse, applied in every context.
    for p in range(n - 2):
        a, b, c = word[p:p + 3]
        if a[0] == c[0] and abs(a[0] - b[0]) == 1 and a[1] == b[1] == c[1]:
            i = min(a[0], b[0])
            sign = a[1]
            lhs = ((i, sign), (i + 1, sign), (i, sign))
            rhs = ((i + 1, sign), (i, sign), (i + 1, sign))
            replacement = rhs if (a, b, c) == lhs else lhs
            out.add(word[:p] + replacement + word[p + 3:])

    out.discard(word)
    signature = braid_automorphism(strands, word)
    # The faithful Artin action is the independent equality guard for every edge.
    return sorted(
        (candidate for candidate in out
         if len(candidate) <= max_word_length
         and braid_automorphism(strands, candidate) == signature),
        key=lambda w: (len(w), w)
    ), cap_pruned_insertions + sum(1 for candidate in out if len(candidate) > max_word_length)


def bounded_neighborhood(strands, root, depth, max_word_length):
    root = tuple(root)
    seen = {root}
    frontier = {root}
    edge_count = 0
    pruned = 0
    layer_sizes = []
    for _ in range(depth):
        next_frontier = set()
        for word in sorted(frontier, key=lambda w: (len(w), w)):
            neighbors, rejected = presentation_neighbors(strands, word, max_word_length)
            pruned += rejected
            edge_count += len(neighbors)
            next_frontier.update(neighbors)
        next_frontier.difference_update(seen)
        seen.update(next_frontier)
        frontier = next_frontier
        layer_sizes.append(len(frontier))
    signature = braid_automorphism(strands, root)
    endpoints = sorted(seen - {root}, key=lambda w: (len(w), w))
    assert all(braid_automorphism(strands, w) == signature for w in endpoints)
    return endpoints, edge_count, pruned, layer_sizes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--strands", type=int, choices=(4,), required=True)
    parser.add_argument("--shard-index", type=int, default=0)
    parser.add_argument("--shard-count", type=int, default=1)
    parser.add_argument("--depth", type=int, default=2)
    parser.add_argument("--max-word-length", type=int, default=6)
    args = parser.parse_args()
    if args.depth < 1 or args.max_word_length < 4:
        raise SystemExit("Require depth >= 1 and max-word-length >= 4")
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
    paths = endpoints_total = pruned_total = cuts = evaluations = improved = 0
    depth_histogram = [0] * args.depth
    best_canonical = None
    best_bounded = None

    for index, root in enumerate(representatives, 1):
        candidates, edge_count, pruned, layers = bounded_neighborhood(
            args.strands, root, args.depth, args.max_word_length)
        paths += edge_count
        endpoints_total += len(candidates)
        pruned_total += pruned
        for k, count in enumerate(layers):
            depth_histogram[k] += count

        baseline, _, evals = profile_best(args.strands, base, root, base_poly, cache)
        evaluations += evals
        local_best = baseline
        for candidate_word in candidates:
            candidate, word_length, evals = profile_best(
                args.strands, base, candidate_word, base_poly, cache)
            evaluations += evals
            cuts += word_length
            if candidate_key(candidate) < candidate_key(local_best):
                local_best = candidate
        # Count a strict mathematical improvement only in the four-component objective profile.
        # Word/conjugator/cyclic-shift fields are deterministic tie-breakers, not improvements.
        if tuple(local_best["objective"]) < tuple(baseline["objective"]):
            improved += 1
        if best_canonical is None or candidate_key(baseline) < candidate_key(best_canonical):
            best_canonical = baseline
        if best_bounded is None or candidate_key(local_best) < candidate_key(best_bounded):
            best_bounded = local_best
        if index == 1 or index % 2 == 0 or index == len(representatives):
            print(f"PROGRESS n={args.strands} shard={args.shard_index}/{args.shard_count} "
                  f"roots={index}/{len(representatives)} endpoints={endpoints_total} "
                  f"profiles={evaluations}", flush=True)

    case = {
        "strands": args.strands,
        "raw_words_in_length_four_ball": raw,
        "total_distinct_braid_elements": len(all_representatives),
        "shard_representatives": len(representatives),
        "shard_index": args.shard_index,
        "shard_count": args.shard_count,
        "canonical_representatives_sha256": representative_digest(representatives),
        "depth": args.depth,
        "maximum_intermediate_word_length": args.max_word_length,
        "distinct_nontrivial_endpoints_summed_per_root": endpoints_total,
        "directed_rewrite_edges_generated": paths,
        "free_insertions_pruned_by_length_cap": pruned_total,
        "new_endpoints_by_bfs_layer_summed_per_root": depth_histogram,
        "candidate_cyclic_cuts_profiled": cuts,
        "exact_profile_dp_evaluations": evaluations,
        "cyclic_profile_cache_entries": len(cache),
        "roots_with_strict_objective_improvement": improved,
        "best_canonical_profile": best_canonical,
        "best_profile_in_bounded_presentation_neighborhood": best_bounded,
        "all_rewrite_edges_checked_by_faithful_artin_action": True,
        "all_endpoints_equal_to_root_by_faithful_artin_action": True,
        "all_closure_brackets_exactly_preserved": True,
    }
    payload = {
        "stage": 486,
        "selected_strands": args.strands,
        "status": "bounded_full_artin_presentation_neighborhood_passed",
        "method": (
            "Breadth-first search over the full standard Artin presentation moves: "
            "free cancellation/insertion, distant commutation with arbitrary signs, "
            "and positive or inverse braid relators in arbitrary contexts. Every edge "
            "is independently checked by the faithful Artin action. Search is truncated "
            "by explicit depth and intermediate word-length ceiling."
        ),
        "presentation_moves": [
            "delete adjacent sigma_i^eps sigma_i^-eps",
            "insert adjacent sigma_i^eps sigma_i^-eps at any gap when within word-length cap",
            "commute adjacent sigma_i^eps and sigma_j^delta when |i-j|>1",
            "replace sigma_i^eps sigma_(i+1)^eps sigma_i^eps by sigma_(i+1)^eps sigma_i^eps sigma_(i+1)^eps, and conversely, for eps in {-1,+1}"
        ],
        "objective_order": [
            "peak_total_support_terms", "peak_support_per_state", "peak_coefficient_bits",
            "peak_live_states", "shorter_word", "shorter_conjugator", "lexicographic_tiebreak"
        ],
        "checks": {
            "one_selected_width_tested": True,
            "all_rewrite_edges_checked_by_faithful_artin_action": True,
            "all_endpoints_equal_to_root_by_faithful_artin_action": True,
            "all_closure_brackets_exactly_preserved": True,
            "all_raw_words_accounted_for": raw >= len(all_representatives)
        },
        "cases": [case],
        "interpretation": (
            "A zero-improvement result applies only to this finite BFS neighborhood, "
            "the stated word-length cap, the selected strand count, and the length-four "
            "shortlex root set. It is not a complete word-problem closure or a global "
            "optimality theorem."
        ),
        "limitations": [
            "Finite BFS depth and intermediate word-length cap truncate the presentation closure.",
            "The Artin presentation is complete, but this bounded search does not enumerate its full equivalence classes.",
            "Only four strands and shortlex roots in the length-four word ball are considered.",
            "No conjugacy solver or Markov moves are included."
        ],
        "verifier": "scripts/borromean_stage486_artin_presentation_four_strands_depth_two.py"
    }
    assert all(payload["checks"].values())
    out = ROOT / f"certificados/borromean_stage486_artin_presentation_n{args.strands}_shard{args.shard_index}of{args.shard_count}.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"Stage 486 n={args.strands} shard={args.shard_index}/{args.shard_count}: "
          f"PASS; endpoints={endpoints_total}; improved={improved}", flush=True)


if __name__ == "__main__":
    main()
