#!/usr/bin/env python3
"""Independent partition audit for the Stage 481 two-step rewrite certificates.

Run after extracting all eight GitHub Actions artifacts into --cert-dir.
Recompute the shortlex roots independently of the Stage 481 search and verify
each deterministic shard digest/cardinality before aggregating measurements.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

from borromean_stage480_one_step_braid_rewrites import (
    canonical_conjugators, representative_digest,
)

ROOT = Path(__file__).resolve().parents[1]


def load_certificate(path: Path, strands: int, shard: int, shard_count: int) -> dict:
    payload = json.loads(path.read_text(encoding="utf-8"))
    assert payload.get("stage") == 481, (path, "wrong stage")
    assert payload.get("selected_strands") == strands, (path, "wrong width")
    assert payload.get("status") == "bounded_two_step_local_rewrite_comparison_passed", path
    checks = payload.get("checks", {})
    for name in ("one_selected_width_tested",
                 "all_endpoints_exactly_equal_by_artin_action",
                 "all_closure_brackets_exactly_preserved",
                 "all_raw_words_accounted_for"):
        assert checks.get(name) is True, (path, f"failed check: {name}")
    cases = payload.get("cases", [])
    assert len(cases) == 1, (path, "expected exactly one case")
    case = cases[0]
    assert case.get("strands") == strands, path
    assert case.get("shard_index") == shard, path
    assert case.get("shard_count") == shard_count, path
    return case


def audit_width(strands: int, cert_dir: Path, shard_count: int = 4) -> dict:
    raw, representatives = canonical_conjugators(strands, 4)
    expected_total = len(representatives)
    partitions = [
        [word for i, word in enumerate(representatives) if i % shard_count == j]
        for j in range(shard_count)
    ]
    cases = []
    for shard, words in enumerate(partitions):
        path = cert_dir / (
            f"borromean_stage481_two_step_rewrite_n{strands}_shard{shard}of{shard_count}.json"
        )
        case = load_certificate(path, strands, shard, shard_count)
        expected_hash = representative_digest(words)
        assert case.get("canonical_representatives_sha256") == expected_hash, (
            path, "independent representative hash mismatch",
            case.get("canonical_representatives_sha256"), expected_hash)
        assert case.get("distinct_braid_elements") == len(words), path
        assert case.get("total_distinct_braid_elements") == expected_total, path
        assert case.get("raw_words_in_length_four_ball") == raw, path
        assert isinstance(case.get("elements_improved_within_two_steps"), int), path
        cases.append(case)
    return {
        "strands": strands,
        "raw_words_in_length_four_ball": raw,
        "distinct_braid_elements": expected_total,
        "shard_cardinalities": [len(x) for x in partitions],
        "all_shard_hashes_match_independent_enumeration": True,
        "rewrite_paths_generated": sum(x["rewrite_paths_generated_through_depth_two"] for x in cases),
        "distinct_nontrivial_words_summed_per_root": sum(
            x["distinct_nontrivial_words_within_two_steps"] for x in cases),
        "candidate_cuts_tested": sum(x["two_step_candidate_cuts_tested"] for x in cases),
        "profile_evaluations": sum(
            x["profile_evaluations_including_shared_base"] for x in cases),
        "elements_improved_summed_over_shards": sum(
            x["elements_improved_within_two_steps"] for x in cases),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cert-dir", type=Path, default=ROOT / "certificados")
    args = parser.parse_args()
    report = {
        "stage": 481,
        "audit": "independent deterministic shard partition and certificate audit",
        "widths": [audit_width(n, args.cert_dir) for n in (2, 3)],
        "interpretation": (
            "Shard hashes and cardinalities certify exact coverage of all shortlex "
            "roots in the length-four braid-word ball. Neighborhood totals are "
            "summed per root; they are not claimed globally unique."
        ),
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    print("STAGE481_INDEPENDENT_PARTITION_AUDIT=PASS")


if __name__ == "__main__":
    main()
