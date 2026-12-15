#!/usr/bin/env python3
"""Stage 498: integrity and scope audit of experimental stages 487--494."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
PAYLOAD = {
  "conclusions": [
    "Independent shard coverage is 2/64, not 64/64.",
    "Stages 489–490 are finite local searches around one four-strand word, not global optimality proofs.",
    "Stages 491 and 493 establish exact saturation thresholds for the specified connectivity automata: 14 and 42 states.",
    "Stage 492 is a free-cancellation lemma for literal conjugate spellings.",
    "Stage 494 confirms Markov bracket factors while frontier width changes 14 to 42; this width is not topological.",
    "The four-strand base in 489–494 is distinct from the Borromean candidate; Stage 495 says its closure has two components, while Stage 497 identifies the separate three-strand candidate as Borromean.",
    "No merge of the experimental branch into main is warranted by this synthesis."
  ],
  "coverage": {
    "independent_shards": {
      "independently_audited": 2,
      "shards": [
        0,
        1
      ],
      "stage487_artifact_id": 16902335304,
      "stage487_workflow_run": 49582020030,
      "stage488_artifact_id": 16901622300,
      "stage488_independent_certificate_committed": false,
      "stage488_workflow_run": 49583713227,
      "total": 64
    },
    "interpretation": "Only shards 0 and 1 of 64 were independently audited; both audit workflows succeeded and uploaded artifacts. This is not a full 64-shard audit.",
    "stage488_pilot_runs": [
      49583019066,
      49583096362
    ]
  },
  "date": "2026-12-15",
  "integrity_checks": {
    "stage489_word_count": 454,
    "stage490_word_count": 16827,
    "stage491_runs": 1024,
    "stage492_conjugator_count": 937,
    "stage493_catalan_count": 42,
    "stage494_cut_checks": 34
  },
  "open_audits": [
    "Reconcile Stage 487 duplicated candidate_cut_comparisons fields against raw artifact/source.",
    "Preserve and inspect Stage 488 independent audit artifact as a versioned certificate if raw artifact remains available.",
    "Do not extrapolate two audited shards to full 64-shard coverage."
  ],
  "source_branch": {
    "head": "5cca827a034c9411b5e95ae67c4787e4c66a79de",
    "merged_into_main": false,
    "name": "stage486-four-strand-depth-two-pilot"
  },
  "stage": 498,
  "stages": {
    "487": {
      "best_profile": [
        66,
        7,
        5,
        14
      ],
      "cyclic_conjugate_classes": 3753,
      "directed_edges": 6540,
      "distinct_braid_elements": 469,
      "distinct_cyclic_rotations_profiled": 116864,
      "endpoints_summed_per_root": 3745,
      "endpoints_with_strict_improvement": 0,
      "exact_closure_polynomial_matches": 116864,
      "layer_1_new_states_summed_per_root": 179,
      "layer_2_new_states_summed_per_root": 3566,
      "limitations": [
        "Only shard 0/64; depth 2; intermediate word length at most 8.",
        "Does not close full braid-word equivalence classes, solve braid conjugacy, include Markov moves, or prove global optimality."
      ],
      "raw_words_length_at_most_4": 1555,
      "recorded_count_inconsistency": {
        "arithmetic": "116684 + 180 = 116864",
        "assessment": "Conflicting duplicated fields; preserve as an unresolved transcription discrepancy pending raw artifact/source reconciliation.",
        "baseline_root_cut_comparisons": 180,
        "counts_object_candidate_cut_comparisons": 116864,
        "top_level_candidate_cut_comparisons": 116684
      },
      "roots_with_strict_improvement": 0,
      "shard_roots": 8
    },
    "488": {
      "artifact_id": 16901622300,
      "artifact_uploaded": true,
      "independent_audit_run": 49583713227,
      "limitations": [
        "Only shard 1/64.",
        "Detailed numeric claims not promoted because the independent certificate was found as a Actions artifact, not a versioned JSON in the inspected branch tree."
      ],
      "pilot_runs": [
        49583019066,
        49583096362
      ],
      "result": "success",
      "scope": "Independent audit of shard 1",
      "versioned_independent_certificate": false
    },
    "489": {
      "all_cyclic_cut_peak_histogram": {
        "14": 7992
      },
      "all_words_match_base_under_faithful_artin_action": true,
      "cyclic_cuts_profiled": 7992,
      "depth": 2,
      "directed_neighbor_edges": 896,
      "distinct_words_including_root": 454,
      "limitations": [
        "Finite neighborhood around one 16-letter four-strand witness.",
        "Only live-state count; Laurent support and coefficients not recomputed.",
        "No Markov moves."
      ],
      "maximum_intermediate_word_length": 18,
      "new_words_by_bfs_layer": [
        90,
        363
      ]
    },
    "490": {
      "all_cyclic_cut_peak_histogram": {
        "14": 301612
      },
      "cyclic_cuts_profiled": 301612,
      "depth": 4,
      "directed_neighbor_edges": 52542,
      "distinct_words_including_root": 16827,
      "limitations": [
        "Finite depth-four neighborhood around one witness.",
        "Only peak live-state count optimized.",
        "No Markov moves or global lower bound."
      ],
      "maximum_intermediate_word_length": 18,
      "new_words_by_bfs_layer": [
        90,
        363,
        3963,
        12410
      ]
    },
    "491": {
      "all_runs_retained_14_nonzero_states_at_layer_six": true,
      "catalan_state_count": 14,
      "exact_sparse_laurent_runs": 1024,
      "interpretation": "Exact saturation threshold for the specified four-strand Temperley-Lieb connectivity automaton; not a knot crossing-number theorem.",
      "minimal_generator_index_patterns": 16,
      "minimum_generator_letters_to_reach_all_states": 6,
      "sign_assignments_per_pattern": 64
    },
    "492": {
      "conjugators_by_length": {
        "0": 1,
        "1": 6,
        "2": 30,
        "3": 150,
        "4": 750
      },
      "lemma": "For literal gamma beta gamma^-1, the cyclic cut after gamma freely reduces to beta.",
      "limitations": [
        "Applies to this literal concatenation and cut only.",
        "Does not cover arbitrary Artin rewrites or Markov moves."
      ],
      "reduced_conjugators_through_length_4": 937
    },
    "493": {
      "catalan_state_count": 42,
      "cyclic_cuts_attaining_42": 5,
      "first_depth_reaching_all_states": 10,
      "limitations": [
        "Connectivity reachability, not universal nonzero Laurent coefficients.",
        "Only one stabilization placement and positive sign tested here.",
        "No global minimum over Markov-equivalent presentations."
      ],
      "minimal_generator_index_patterns": 768,
      "minimum_generator_letters_to_reach_all_states": 10,
      "positive_stabilization_final_layer_live_states": 28,
      "positive_stabilization_maximum_over_17_cyclic_cuts": 42
    },
    "494": {
      "base_peak_live_states_all_16_cuts": 14,
      "base_word_length": 16,
      "cuts_attaining_42_per_stabilization": 5,
      "cuts_per_stabilization": 17,
      "exact_bracket_matches_per_stabilization": 17,
      "interpretation": "Both stabilizations match expected bracket factors on all cuts; observed frontier width changes 14 to 42, proving this measured width is presentation/algorithm dependent, not a link invariant.",
      "limitations": [
        "Exact check for this base word and its two one-step stabilizations only.",
        "No minimization over all Markov-equivalent presentations."
      ],
      "negative_markov_factor": "-A^(-3)",
      "positive_and_negative_peak_over_cuts": 42,
      "positive_markov_factor": "-A^3",
      "stabilized_word_length": 17
    }
  },
  "status": "experimental_trail_487_494_consolidated_with_scope_and_integrity_audit",
  "verifier": "scripts/borromean_stage498_experimental_trail_synthesis.py"
}
def main():
    s = PAYLOAD["stages"]
    assert s["487"]["distinct_cyclic_rotations_profiled"] == 116864
    discrepancy = s["487"]["recorded_count_inconsistency"]
    assert discrepancy["counts_object_candidate_cut_comparisons"] == 116864
    assert discrepancy["top_level_candidate_cut_comparisons"] == 116684
    assert discrepancy["baseline_root_cut_comparisons"] == 180
    assert 116684 + 180 == 116864
    assert s["489"]["distinct_words_including_root"] == sum([1] + s["489"]["new_words_by_bfs_layer"])
    assert s["490"]["distinct_words_including_root"] == sum([1] + s["490"]["new_words_by_bfs_layer"])
    assert s["491"]["exact_sparse_laurent_runs"] == s["491"]["minimal_generator_index_patterns"] * s["491"]["sign_assignments_per_pattern"]
    assert s["492"]["reduced_conjugators_through_length_4"] == sum(s["492"]["conjugators_by_length"].values())
    assert s["493"]["catalan_state_count"] == 42
    assert s["494"]["exact_bracket_matches_per_stabilization"] == s["494"]["cuts_per_stabilization"]
    assert PAYLOAD["coverage"]["independent_shards"]["independently_audited"] == 2
    assert PAYLOAD["coverage"]["independent_shards"]["total"] == 64
    out = ROOT / "certificados/borromean_stage498_sintese_trilha_experimental.json"
    out.write_text(json.dumps(PAYLOAD, indent=2, ensure_ascii=False, sort_keys=True) + "\\n", encoding="utf-8")
    print("Stage 498: PASS (Stage 487 discrepancy explicitly retained)")
if __name__ == "__main__":
    main()
