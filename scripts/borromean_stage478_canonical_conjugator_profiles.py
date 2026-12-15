#!/usr/bin/env python3
"""Stage 478: profile only shortlex-canonical representatives of short braid elements."""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp

from borromean_stage476_length_four_conjugation_optimizer import inverse, objective
from borromean_stage468_laurent_growth_profile import run_profile
from borromean_stage466_sparse_laurent_dp import sparse_to_sympy
from borromean_stage477_artin_action_deduplication import braid_automorphism, words_through_length

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage470_adversarial_laurent_search.json"
BASELINE = ROOT / "certificados/borromean_stage476_length_four_conjugation_optimizer.json"


def canonical_conjugators(strands, maximum=4):
    """First word in length-then-lexicographic enumeration for each braid element."""
    reps = {}
    raw = 0
    for word in words_through_length(strands, maximum):
        raw += 1
        signature = json.dumps(braid_automorphism(strands, word), separators=(",", ":"))
        if signature not in reps:
            reps[signature] = tuple(word)
    ordered = sorted(reps.values(), key=lambda w: (len(w), w))
    return raw, ordered


def main():
    source = json.loads(SOURCE.read_text())
    baseline = json.loads(BASELINE.read_text())
    expected = {int(x["strands"]): x for x in baseline["cases"]}
    results = []
    for witness in source["cases"]:
        strands = int(witness["strands"])
        base = tuple((int(g), int(s)) for g, s in witness["best_word"])
        base_poly, _ = run_profile(strands, base)
        raw_count, conjugators = canonical_conjugators(strands, 4)
        candidates = []
        for conjugator in conjugators:
            conjugate = conjugator + base + inverse(conjugator)
            conjugate_poly, _ = run_profile(strands, conjugate)
            exact = sp.expand(sparse_to_sympy(conjugate_poly) -
                              sparse_to_sympy(base_poly)) == 0
            assert exact, (strands, conjugator)
            for shift in range(len(conjugate)):
                rotated = conjugate[shift:] + conjugate[:shift]
                _, layers = run_profile(strands, rotated)
                candidates.append({
                    "conjugator": [[g, s] for g, s in conjugator],
                    "cyclic_shift": shift,
                    "word_length": len(rotated),
                    "objective": list(objective(layers))
                })
        best = min(candidates, key=lambda x: (tuple(x["objective"]), x["word_length"],
                                               len(x["conjugator"]), x["conjugator"],
                                               x["cyclic_shift"]))
        prior = expected[strands]
        assert tuple(best["objective"]) == tuple(prior["best_objective"])
        assert best["conjugator"] == prior["best_conjugator"]
        assert best["cyclic_shift"] == prior["best_cyclic_shift"]
        results.append({
            "strands": strands,
            "raw_conjugator_words": raw_count,
            "distinct_braid_elements": len(conjugators),
            "duplicate_word_representations": raw_count - len(conjugators),
            "canonical_presentations_and_cuts_tested": len(candidates),
            "exact_closure_bracket_checks": len(conjugators),
            "best_candidate": best,
            "all_canonical_conjugates_preserve_closure_bracket": True,
            "matches_stage476_best_exactly": True
        })
    payload = {
        "stage": 478,
        "status": "canonical_representative_profile_reduction_passed",
        "method": "Deduplicate conjugator words using the faithful Artin action; retain the shortlex-minimal word for each braid element in the finite length-four ball; profile every cyclic cut of each canonical conjugate.",
        "canonical_choice": "Shortest word first, then lexicographically smallest generator-index/sign sequence among all words of length at most four representing that braid element.",
        "checks": {
            "all_three_widths_tested": len(results) == len(source["cases"]),
            "all_canonical_conjugates_exactly_preserve_closure_bracket": all(x["all_canonical_conjugates_preserve_closure_bracket"] for x in results),
            "all_best_candidates_match_stage476": all(x["matches_stage476_best_exactly"] for x in results),
            "all_raw_words_accounted_for": all(x["raw_conjugator_words"] == x["distinct_braid_elements"] + x["duplicate_word_representations"] for x in results)
        },
        "cases": results,
        "limitations": [
            "Canonical representatives are shortlex-minimal only within the enumerated length-four word ball.",
            "Profiling one canonical word per braid element does not optimize over all alternate word spellings of that element.",
            "The result does not solve braid conjugacy or Markov equivalence."
        ],
        "source_certificates": [
            "certificados/borromean_stage470_adversarial_laurent_search.json",
            "certificados/borromean_stage476_length_four_conjugation_optimizer.json"
        ],
        "verifier": "scripts/borromean_stage478_canonical_conjugator_profiles.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    out = ROOT / "certificados/borromean_stage478_canonical_conjugator_profiles.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    for item in results:
        print(f"n={item['strands']} raw={item['raw_conjugator_words']} "
              f"distinct={item['distinct_braid_elements']} "
              f"cuts={item['canonical_presentations_and_cuts_tested']} "
              f"best={item['best_candidate']['objective']} "
              f"x={item['best_candidate']['conjugator']} shift={item['best_candidate']['cyclic_shift']}")
    print("Stage 478: PASS")


if __name__ == "__main__":
    main()
