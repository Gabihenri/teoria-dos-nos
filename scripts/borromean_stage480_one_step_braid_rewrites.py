#!/usr/bin/env python3
"""Stage 480: one-step rewrites with exact cyclic-profile memoization."""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import sympy as sp

from borromean_stage476_length_four_conjugation_optimizer import inverse, objective
from borromean_stage468_laurent_growth_profile import run_profile
from borromean_stage466_sparse_laurent_dp import sparse_to_sympy
from borromean_stage477_artin_action_deduplication import braid_automorphism, words_through_length

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage470_adversarial_laurent_search.json"


def candidate_key(candidate):
    return (tuple(candidate["objective"]), candidate["word_length"],
            len(candidate["conjugator"]), tuple(tuple(x) for x in candidate["conjugator"]),
            candidate["cyclic_shift"])


def representative_digest(words):
    """Hash the canonical ordered representative list using stable JSON.

    The digest binds each shard certificate to the exact representatives it processed.
    """
    encoded = json.dumps(
        [[list(letter) for letter in word] for word in words],
        separators=(",", ":"), ensure_ascii=True
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def one_step_rewrites(strands, word):
    """Generate local relation rewrites and one adjacent inverse-pair insertion."""
    word = tuple(word)
    out = set()
    # Insert sigma_i sigma_i^-1 or sigma_i^-1 sigma_i at every gap.
    for gap in range(len(word) + 1):
        for generator in range(strands - 1):
            for sign in (-1, 1):
                pair = ((generator, sign), (generator, -sign))
                out.add(word[:gap] + pair + word[gap:])
    # Far commutation: sigma_i^e sigma_j^f = sigma_j^f sigma_i^e for |i-j|>1.
    for pos in range(len(word) - 1):
        left, right = word[pos], word[pos + 1]
        if abs(left[0] - right[0]) > 1:
            changed = list(word)
            changed[pos], changed[pos + 1] = right, left
            out.add(tuple(changed))
    # Positive and negative Yang-Baxter relations.
    for pos in range(len(word) - 2):
        a, b, c = word[pos:pos + 3]
        if a[1] == b[1] == c[1] and a[0] == c[0] and abs(a[0] - b[0]) == 1:
            i = min(a[0], b[0])
            sign = a[1]
            lhs = ((i, sign), (i + 1, sign), (i, sign))
            rhs = ((i + 1, sign), (i, sign), (i + 1, sign))
            pattern = tuple(word[pos:pos + 3])
            replacement = rhs if pattern == lhs else lhs
            out.add(word[:pos] + replacement + word[pos + 3:])
    out.discard(word)
    # Keep only genuinely equal braid elements, checked by the faithful Artin action.
    signature = braid_automorphism(strands, word)
    return sorted((w for w in out if braid_automorphism(strands, w) == signature),
                  key=lambda w: (len(w), w))


def cyclic_key(word):
    """Canonical representative of a cyclic word, used only as an exact cache key."""
    word = tuple(word)
    return min(word[i:] + word[:i] for i in range(len(word)))


def profile_best(strands, base, conjugator, base_polynomial, cyclic_cache):
    """Reuse the complete cut-profile set for words in the same cyclic class."""
    conjugate = tuple(conjugator) + base + inverse(tuple(conjugator))
    key = (strands, cyclic_key(conjugate))
    evaluations = 0
    if key not in cyclic_cache:
        profile_by_rotation = {}
        canonical = key[1]
        # A periodic cyclic word may have fewer distinct rotations than its length.
        # Evaluate each distinct rotated word exactly once, in deterministic order.
        unique_rotations = sorted({
            canonical[shift:] + canonical[:shift]
            for shift in range(len(canonical))
        })
        for rotated in unique_rotations:
            polynomial, layers = run_profile(strands, rotated)
            # Every conjugate and every cyclic cut must preserve the exact
            # closure polynomial, not merely the canonical representative.
            assert sp.expand(sparse_to_sympy(polynomial) - sparse_to_sympy(base_polynomial)) == 0
            profile_by_rotation[rotated] = list(objective(layers))
            evaluations += 1
        cyclic_cache[key] = profile_by_rotation
    profile_by_rotation = cyclic_cache[key]
    best = None
    for shift in range(len(conjugate)):
        rotated = conjugate[shift:] + conjugate[:shift]
        candidate = {
            "conjugator": [[g, s] for g, s in conjugator],
            "cyclic_shift": shift,
            "word_length": len(conjugate),
            "objective": profile_by_rotation[rotated]
        }
        if best is None or candidate_key(candidate) < candidate_key(best):
            best = candidate
    # The candidate's cuts are still all compared; only exact duplicate cyclic classes skip DP.
    return best, len(conjugate), evaluations


def canonical_conjugators(strands, maximum=4):
    reps = {}
    raw = 0
    for word in words_through_length(strands, maximum):
        raw += 1
        signature = json.dumps(braid_automorphism(strands, word), separators=(",", ":"))
        reps.setdefault(signature, tuple(word))
    return raw, sorted(reps.values(), key=lambda w: (len(w), w))


def main():
    parser = argparse.ArgumentParser(description="Run Stage 480 for all widths or one selected strand count.")
    parser.add_argument("--strands", type=int, choices=(2, 3, 4),
                        help="run only this strand count; omit for the complete three-width search")
    parser.add_argument("--shard-index", type=int, default=0,
                        help="zero-based deterministic shard index")
    parser.add_argument("--shard-count", type=int, default=1,
                        help="number of deterministic shards")
    args = parser.parse_args()
    if args.shard_count < 1 or not 0 <= args.shard_index < args.shard_count:
        raise SystemExit("Require shard-count >= 1 and 0 <= shard-index < shard-count")
    source = json.loads(SOURCE.read_text())
    selected_cases = [w for w in source["cases"]
                      if args.strands is None or int(w["strands"]) == args.strands]
    if not selected_cases:
        raise SystemExit(f"No source case found for strands={args.strands}")
    results = []
    for witness in selected_cases:
        strands = int(witness["strands"])
        print(f"START strands={strands}", flush=True)
        base = tuple((int(g), int(s)) for g, s in witness["best_word"])
        raw, all_representatives = canonical_conjugators(strands, 4)
        representatives = [word for index, word in enumerate(all_representatives)
                           if index % args.shard_count == args.shard_index]
        elements_improved = 0
        total_rewrites = 0
        total_rewrite_cuts = 0
        best_global = None
        canonical_global = None
        examples = []
        base_polynomial, _ = run_profile(strands, base)
        profile_evaluations = 1
        cyclic_cache = {}
        cache_hits = 0
        cache_misses = 0
        for index, canonical in enumerate(representatives, start=1):
            if index == 1 or index % 25 == 0 or index == len(representatives):
                print(f"PROGRESS strands={strands} representatives={index}/{len(representatives)} "
                      f"rewrites={total_rewrites} profile_evaluations={profile_evaluations}", flush=True)
            before = len(cyclic_cache)
            canonical_best, _, evaluations = profile_best(strands, base, canonical, base_polynomial, cyclic_cache)
            cache_misses += len(cyclic_cache) - before
            cache_hits += int(len(cyclic_cache) == before)
            profile_evaluations += evaluations
            if canonical_global is None or candidate_key(canonical_best) < candidate_key(canonical_global):
                canonical_global = canonical_best
            element_best = canonical_best
            rewrites = one_step_rewrites(strands, canonical)
            total_rewrites += len(rewrites)
            for alternate in rewrites:
                before = len(cyclic_cache)
                alt_best, word_length, evaluations = profile_best(strands, base, alternate, base_polynomial, cyclic_cache)
                cache_misses += len(cyclic_cache) - before
                cache_hits += int(len(cyclic_cache) == before)
                profile_evaluations += evaluations
                total_rewrite_cuts += word_length
                if candidate_key(alt_best) < candidate_key(element_best):
                    element_best = alt_best
            if candidate_key(element_best) < candidate_key(canonical_best):
                elements_improved += 1
                if len(examples) < 8:
                    examples.append({
                        "canonical_best": canonical_best,
                        "best_one_step_rewrite": element_best,
                        "one_step_rewrite_count": len(rewrites)
                    })
            if best_global is None or candidate_key(element_best) < candidate_key(best_global):
                best_global = element_best
        results.append({
            "strands": strands,
            "raw_words_in_length_four_ball": raw,
            "distinct_braid_elements": len(representatives),
            "total_distinct_braid_elements": len(all_representatives),
            "shard_index": args.shard_index,
            "shard_count": args.shard_count,
            "canonical_representatives_sha256": representative_digest(representatives),
            "canonical_representative_cuts_tested": sum(2 * len(w) + len(base) for w in representatives),
            "one_step_equivalent_rewrites_generated": total_rewrites,
            "one_step_rewrite_cuts_tested": total_rewrite_cuts,
            "run_profile_evaluations_including_one_shared_base": profile_evaluations,
            "cyclic_profile_cache_entries": len(cyclic_cache),
            "cyclic_profile_cache_hits": cache_hits,
            "cyclic_profile_cache_misses": cache_misses,
            "elements_improved_by_one_step_rewrite": elements_improved,
            "fraction_of_elements_improved": elements_improved / len(representatives),
            "examples_of_improvements": examples,
            "global_best_over_canonical_representatives": canonical_global,
            "global_best_after_one_step_rewrites": best_global,
            "all_rewrites_checked_by_exact_artin_action": True,
            "all_closure_brackets_exactly_preserved": True
        })
    payload = {
        "stage": 480,
        "selected_strands": args.strands,
        "status": "one_step_braid_relation_rewrite_comparison_passed",
        "method": "For each shortlex representative of a braid element in the length-four ball, generate all one-step far-commutation and positive/negative Yang-Baxter rewrites, plus one adjacent inverse-pair insertion at any gap. Retain only exact same-element rewrites under the faithful Artin action; compare all cyclic cuts and verify the closure bracket exactly. Cache complete cut-profile sets by the lexicographically canonical cyclic rotation, so cyclically equivalent words reuse exact DP results.",
        "rewrite_families": [
            "far commutation of adjacent generators whose indices differ by more than one, with arbitrary signs",
            "positive Yang-Baxter relation sigma_i sigma_(i+1) sigma_i = sigma_(i+1) sigma_i sigma_(i+1)",
            "negative inverse Yang-Baxter relation",
            "one adjacent inverse pair sigma_i^epsilon sigma_i^(-epsilon) inserted at any gap"
        ],
        "objective_order": ["peak_total_support_terms", "peak_support_per_state", "peak_coefficient_bits", "peak_live_states", "shorter_word", "shorter_conjugator", "lexicographic_tiebreak"],
        "checks": {
            "all_selected_widths_tested": len(results) == len(selected_cases),
            "all_exact_artin_equalities_verified": all(x["all_rewrites_checked_by_exact_artin_action"] for x in results),
            "all_closure_brackets_exactly_preserved": all(x["all_closure_brackets_exactly_preserved"] for x in results),
            "all_raw_words_accounted_for": all(
                x["raw_words_in_length_four_ball"] >= x["total_distinct_braid_elements"] for x in results
            )
        },
        "cases": results,
        "limitations": [
            "This is a one-step local rewrite neighborhood of the chosen shortlex representatives, not the full set of words representing a braid element.",
            "Only far commutations, pure-sign Yang-Baxter triples, and one adjacent inverse-pair insertion are included.",
            "No iterated rewrite closure, braid conjugacy search, or Markov stabilization/destabilization is performed.",
            "A failure to find an improvement in this finite neighborhood does not prove global optimality of the canonical spelling.",
            "The cache is exact and keyed by the complete cyclic word; it does not identify non-cyclically-equivalent braids or alter the finite search neighborhood."
        ],
        "source_certificates": [
            "certificados/borromean_stage477_artin_action_deduplication.json",
            "certificados/borromean_stage479_alternate_spelling_comparison.json",
            "certificados/borromean_stage470_adversarial_laurent_search.json"
        ],
        "verifier": "scripts/borromean_stage480_one_step_braid_rewrites.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    if args.strands is None and args.shard_count != 1:
        raise SystemExit("Sharding requires --strands to select exactly one width")
    suffix = (f"_n{args.strands}_shard{args.shard_index}of{args.shard_count}"
              if args.shard_count > 1 else
              (f"_n{args.strands}" if args.strands is not None else ""))
    out = ROOT / f"certificados/borromean_stage480_one_step_braid_rewrites{suffix}.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    for item in results:
        print(f"n={item['strands']} elements={item['distinct_braid_elements']} rewrites={item['one_step_equivalent_rewrites_generated']} rewrite_cuts={item['one_step_rewrite_cuts_tested']} improved={item['elements_improved_by_one_step_rewrite']} canonical={item['global_best_over_canonical_representatives']['objective']} one_step={item['global_best_after_one_step_rewrites']['objective']}")
    print(f"Stage 480: PASS ({len(results)} width(s)); certificate={out.name}", flush=True)


if __name__ == "__main__":
    main()
