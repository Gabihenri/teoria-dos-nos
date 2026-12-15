#!/usr/bin/env python3
"""Validate a Stage 501 shard certificate against the frozen Stage 500 partition."""
import argparse, json
from pathlib import Path

EXPECTED = {
  2: ("32a808b66da4ee1ebbb711f4192559e59991709c6d64d7d945eeb458cbf3ad5b", 8),
  3: ("84ba833c34d12f5d76ef3d51431f0341dd2130041b5fb9cfa66216534420fa43", 8),
  4: ("024fc66004e252000b9b165cebe61beec55083b469877d39e83259e2e7ef6116", 8),
  5: ("00d47da154bb187746bfd7c64a90509fd4582b0c7f57bf32e0c908ba37037975", 8),
}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--certificate",type=Path,required=True)
    p.add_argument("--shard-index",type=int,choices=EXPECTED,required=True)
    a=p.parse_args()
    data=json.loads(a.certificate.read_text(encoding="utf-8"))
    assert data["stage"]==486
    assert data["status"]=="bounded_full_artin_presentation_neighborhood_passed"
    assert data["selected_strands"]==4
    assert data["checks"] and all(data["checks"].values()), data.get("checks")
    assert len(data["cases"])==1
    case=data["cases"][0]
    digest,roots=EXPECTED[a.shard_index]
    assert case["shard_index"]==a.shard_index
    assert case["shard_count"]==64
    assert case["shard_representatives"]==roots
    assert case["canonical_representatives_sha256"]==digest
    assert case["depth"]==2 and case["maximum_intermediate_word_length"]==8
    assert case["all_rewrite_edges_checked_by_faithful_artin_action"]
    assert case["all_endpoints_equal_to_root_by_faithful_artin_action"]
    assert case["all_closure_brackets_exactly_preserved"]
    print(json.dumps({
      "stage":501,"shard":a.shard_index,"status":"PASS",
      "roots":case["shard_representatives"],"sha256":digest,
      "endpoints":case["distinct_nontrivial_endpoints_summed_per_root"],
      "directed_edges":case["directed_rewrite_edges_generated"],
      "candidate_cuts":case["candidate_cyclic_cuts_profiled"],
      "dp_evaluations":case["exact_profile_dp_evaluations"],
      "strict_improvements":case["roots_with_strict_objective_improvement"],
      "profile":case["best_canonical_profile"]
    },ensure_ascii=False,sort_keys=True))
if __name__=="__main__": main()
