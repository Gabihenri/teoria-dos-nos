#!/usr/bin/env python3
"""Aggregate deterministic Stage 480 four-strand shards without rerunning DP."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

from borromean_stage477_artin_action_deduplication import (
    braid_automorphism, words_through_length,
)


def representative_digest(words):
    """Hash the canonical ordered representative list using stable JSON."""
    encoded = json.dumps(
        [[list(letter) for letter in word] for word in words],
        separators=(",", ":"), ensure_ascii=True
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def independently_recompute_four_strand_partition():
    """Re-enumerate the raw word ball and its Artin-action classes.

    The shard certificates contain counts rather than representative lists, so
    the aggregator independently reconstructs the deterministic modulo-10
    bucket sizes instead of trusting the certificates' raw-word boolean.
    """
    raw_count = 0
    representatives = {}
    for word in words_through_length(4, 4):
        raw_count += 1
        signature = json.dumps(
            braid_automorphism(4, word), separators=(",", ":")
        )
        representatives.setdefault(signature, tuple(word))
    ordered = sorted(
        representatives.values(), key=lambda word: (len(word), word)
    )
    buckets = [
        [word for index, word in enumerate(ordered) if index % 10 == shard]
        for shard in range(10)
    ]
    bucket_sizes = [len(bucket) for bucket in buckets]
    bucket_digests = [representative_digest(bucket) for bucket in buckets]
    return raw_count, len(ordered), bucket_sizes, bucket_digests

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

    # Re-enumerate every raw word and every Artin-action class independently
    # of the shard certificates. Check the exact expected modulo-10 bucket
    # cardinality, not merely raw_words >= distinct_elements.
    raw_count, representative_count, expected_bucket_sizes, expected_bucket_digests = (
        independently_recompute_four_strand_partition()
    )
    if raw_count != 1555 or representative_count != 469:
        raise SystemExit(
            f"Unexpected recomputed raw partition: raw={raw_count}, "
            f"representatives={representative_count}"
        )
    for case in cases:
        index = case["shard_index"]
        if case["raw_words_in_length_four_ball"] != raw_count:
            raise SystemExit(f"Shard {index} reports an inconsistent raw-word count")
        if case["distinct_braid_elements"] != expected_bucket_sizes[index]:
            raise SystemExit(
                f"Shard {index} count {case['distinct_braid_elements']} does not "
                f"match independently recomputed bucket size {expected_bucket_sizes[index]}"
            )
        if case.get("canonical_representatives_sha256") != expected_bucket_digests[index]:
            raise SystemExit(
                f"Shard {index} representative-list digest does not match "
                "the independently recomputed modulo-10 bucket"
            )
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
        "all_raw_words_accounted_for": raw_count == 1555 and representative_count == 469,
        "all_469_representatives_partitioned_exactly_once": all(
            c["canonical_representatives_sha256"] == expected_bucket_digests[c["shard_index"]]
            for c in cases
        )}
    full["raw_word_partition_audit"] = {
        "method": "independent exhaustive re-enumeration of words_through_length(4, 4), exact Artin-action deduplication, and comparison of each modulo-10 bucket's cardinality and SHA-256 digest of its canonical ordered representative list",
        "raw_words_recomputed": raw_count,
        "distinct_representatives_recomputed": representative_count,
        "expected_shard_bucket_sizes": expected_bucket_sizes,
        "certificate_shard_bucket_sizes": [
            next(c["distinct_braid_elements"] for c in cases if c["shard_index"] == i)
            for i in range(10)
        ],
        "expected_shard_representative_sha256": expected_bucket_digests,
        "certificate_shard_representative_sha256": [
            next(c["canonical_representatives_sha256"] for c in cases if c["shard_index"] == i)
            for i in range(10)
        ],
    }
    out = Path("certificados/borromean_stage480_one_step_braid_rewrites_n4.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(full, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"PASS: 10 shards; 469/469 representatives; rewrites={result['one_step_equivalent_rewrites_generated']}; "
        f"improved={result['elements_improved_by_one_step_rewrite']}; "
        f"best={result['global_best_after_one_step_rewrites']['objective']}")

if __name__ == "__main__":
    main()
