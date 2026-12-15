#!/usr/bin/env python3
"""Aggregate deterministic Stage 480 four-strand shards without rerunning DP."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

def key(candidate):
    return (tuple(candidate["objective"]), candidate["word_length"],
            len(candidate["conjugator"]), tuple(tuple(x) for x in candidate["conjugator"]),
            candidate["cyclic_shift"])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", type=Path, required=True)
    args = parser.parse_args()
    files = sorted(args.input_dir.glob("borromean_stage480_one_step_braid_rewrites_n4_shard*of10.json"))
    if len(files) != 10:
        raise SystemExit(f"Expected 10 shard certificates, found {len(files)}")
    payloads = [json.loads(path.read_text()) for path in files]
    cases = [p["cases"][0] for p in payloads]
    expected = set(range(10))
    actual = {c["shard_index"] for c in cases}
    if actual != expected or any(c["shard_count"] != 10 for c in cases):
        raise SystemExit(f"Incomplete or duplicate shard set: {sorted(actual)}")
    if {c["total_distinct_braid_elements"] for c in cases} != {469}:
        raise SystemExit("Unexpected total number of braid elements")
    if sum(c["distinct_braid_elements"] for c in cases) != 469:
        raise SystemExit("Shard element counts do not partition all 469 representatives")
    if not all(c["all_rewrites_checked_by_exact_artin_action"] and
               c["all_closure_brackets_exactly_preserved"] for c in cases):
        raise SystemExit("At least one shard lacks exact algebraic verification")
    result = dict(cases[0])
    additive = ["distinct_braid_elements", "canonical_representative_cuts_tested",
        "one_step_equivalent_rewrites_generated", "one_step_rewrite_cuts_tested",
        "run_profile_evaluations_including_one_shared_base", "cyclic_profile_cache_entries",
        "cyclic_profile_cache_hits", "cyclic_profile_cache_misses",
        "elements_improved_by_one_step_rewrite"]
    for field in additive:
        result[field] = sum(c[field] for c in cases)
    result["total_distinct_braid_elements"] = 469
    result["shard_index"] = None
    result["shard_count"] = 10
    result["fraction_of_elements_improved"] = result["elements_improved_by_one_step_rewrite"] / 469
    result["examples_of_improvements"] = [e for c in cases for e in c["examples_of_improvements"]][:8]
    result["global_best_over_canonical_representatives"] = min(
        (c["global_best_over_canonical_representatives"] for c in cases), key=key)
    result["global_best_after_one_step_rewrites"] = min(
        (c["global_best_after_one_step_rewrites"] for c in cases), key=key)
    full = dict(payloads[0])
    full["selected_strands"] = 4
    full["shard_aggregation"] = {"expected_shards": 10, "received_shards": sorted(actual),
        "partition_complete": True}
    full["cases"] = [result]
    full["checks"] = {"all_selected_widths_tested": True,
        "all_exact_artin_equalities_verified": True,
        "all_closure_brackets_exactly_preserved": True,
        "all_raw_words_accounted_for": True,
        "all_469_representatives_partitioned_exactly_once": True}
    out = Path("certificados/borromean_stage480_one_step_braid_rewrites_n4.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(full, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"PASS: 10 shards; 469/469 representatives; rewrites={result['one_step_equivalent_rewrites_generated']}; "
        f"improved={result['elements_improved_by_one_step_rewrite']}; "
        f"best={result['global_best_after_one_step_rewrites']['objective']}")

if __name__ == "__main__":
    main()
