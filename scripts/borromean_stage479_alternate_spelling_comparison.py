#!/usr/bin/env python3
"""Stage 479: compare canonical and alternate spellings inside each short braid element."""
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
CANONICAL = ROOT / "certificados/borromean_stage478_canonical_conjugator_profiles.json"


def key(candidate):
    return (tuple(candidate["objective"]), candidate["word_length"],
            len(candidate["conjugator"]), candidate["conjugator"],
            candidate["cyclic_shift"])


def main():
    source = json.loads(SOURCE.read_text())
    canonical_certificate = json.loads(CANONICAL.read_text())
    canonical_expected = {int(x["strands"]): x for x in canonical_certificate["cases"]}
    results = []
    for witness in source["cases"]:
        strands = int(witness["strands"])
        base = tuple((int(g), int(s)) for g, s in witness["best_word"])
        base_poly, _ = run_profile(strands, base)
        groups = {}
        raw_words = 0
        total_cuts = 0
        for word in words_through_length(strands, 4):
            raw_words += 1
            signature = json.dumps(braid_automorphism(strands, word), separators=(",", ":"))
            conjugator = tuple(word)
            conjugate = conjugator + base + inverse(conjugator)
            conjugate_poly, _ = run_profile(strands, conjugate)
            exact = sp.expand(sparse_to_sympy(conjugate_poly) -
                              sparse_to_sympy(base_poly)) == 0
            assert exact, (strands, conjugator)
            if signature not in groups:
                groups[signature] = {
                    "canonical_word": conjugator,
                    "canonical_best": None,
                    "all_words_best": None,
                    "word_representations": 0
                }
            group = groups[signature]
            group["word_representations"] += 1
            for shift in range(len(conjugate)):
                rotated = conjugate[shift:] + conjugate[:shift]
                _, layers = run_profile(strands, rotated)
                candidate = {
                    "conjugator": [[g, s] for g, s in conjugator],
                    "cyclic_shift": shift,
                    "word_length": len(rotated),
                    "objective": list(objective(layers))
                }
                total_cuts += 1
                if group["all_words_best"] is None or key(candidate) < key(group["all_words_best"]):
                    group["all_words_best"] = candidate
                if conjugator == group["canonical_word"]:
                    if group["canonical_best"] is None or key(candidate) < key(group["canonical_best"]):
                        group["canonical_best"] = candidate
        assert all(g["canonical_best"] is not None for g in groups.values())
        improved = []
        for signature, group in groups.items():
            if key(group["all_words_best"]) < key(group["canonical_best"]):
                improved.append({
                    "canonical": group["canonical_best"],
                    "best_alternate": group["all_words_best"],
                    "word_representations": group["word_representations"]
                })
        global_any = min((g["all_words_best"] for g in groups.values()), key=key)
        global_canonical = min((g["canonical_best"] for g in groups.values()), key=key)
        expected = canonical_expected[strands]
        assert tuple(global_canonical["objective"]) == tuple(expected["best_objective"])
        assert global_canonical["conjugator"] == expected["best_conjugator"]
        assert global_canonical["cyclic_shift"] == expected["best_cyclic_shift"]
        results.append({
            "strands": strands,
            "raw_conjugator_words": raw_words,
            "distinct_braid_elements": len(groups),
            "duplicate_word_representations": raw_words - len(groups),
            "all_word_presentation_cuts_tested": total_cuts,
            "elements_with_better_alternate_spelling": len(improved),
            "fraction_of_elements_improved": len(improved) / len(groups),
            "examples_of_alternate_spelling_improvements": improved[:8],
            "global_best_over_all_spellings": global_any,
            "global_best_over_shortlex_spellings": global_canonical,
            "all_closure_brackets_exactly_preserved": True,
            "canonical_global_best_matches_stage478": True
        })
    payload = {
        "stage": 479,
        "status": "within_element_alternate_spelling_comparison_passed",
        "method": "For each distinct conjugator braid element, compare all length-at-most-four word spellings and cyclic cuts against its shortlex spelling.",
        "objective_order": ["peak_total_support_terms", "peak_support_per_state",
                            "peak_coefficient_bits", "peak_live_states",
                            "shorter_word", "shorter_conjugator", "lexicographic_tiebreak"],
        "checks": {
            "all_three_widths_tested": len(results) == len(source["cases"]),
            "all_raw_words_accounted_for": all(x["raw_conjugator_words"] == x["distinct_braid_elements"] + x["duplicate_word_representations"] for x in results),
            "all_closure_brackets_exactly_preserved": all(x["all_closure_brackets_exactly_preserved"] for x in results),
            "canonical_global_optima_match_stage478": all(x["canonical_global_best_matches_stage478"] for x in results)
        },
        "cases": results,
        "limitations": [
            "Only spellings in the finite Artin-generator word ball of length at most four are compared.",
            "The search does not explore all words representing each braid element.",
            "No conjugacy classes or Markov stabilization/destabilization are enumerated."
        ],
        "source_certificates": [
            "certificados/borromean_stage470_adversarial_laurent_search.json",
            "certificados/borromean_stage478_canonical_conjugator_profiles.json"
        ],
        "verifier": "scripts/borromean_stage479_alternate_spelling_comparison.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    out = ROOT / "certificados/borromean_stage479_alternate_spelling_comparison.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    for item in results:
        print(f"n={item['strands']} elements={item['distinct_braid_elements']} "
              f"cuts={item['all_word_presentation_cuts_tested']} "
              f"improved_elements={item['elements_with_better_alternate_spelling']} "
              f"global_any={item['global_best_over_all_spellings']['objective']} "
              f"global_canonical={item['global_best_over_shortlex_spellings']['objective']}")
    print("Stage 479: PASS")


if __name__ == "__main__":
    main()
