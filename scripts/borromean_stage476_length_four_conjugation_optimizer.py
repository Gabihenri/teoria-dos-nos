#!/usr/bin/env python3
"""Stage 476: joint conjugator-length-four and cyclic-cut optimization."""
from __future__ import annotations
import itertools
import json
from pathlib import Path
import sympy as sp

from borromean_stage468_laurent_growth_profile import run_profile
from borromean_stage466_sparse_laurent_dp import sparse_to_sympy

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage470_adversarial_laurent_search.json"


def inverse(word):
    return tuple((g, -s) for g, s in reversed(word))


def objective(layers):
    return (
        max(x["total_support_terms"] for x in layers),
        max(x["max_support_per_state"] for x in layers),
        max(x["max_coefficient_bits"] for x in layers),
        max(x["live_states"] for x in layers)
    )


def conjugators(strands):
    alphabet = [(g, s) for g in range(strands - 1) for s in (-1, 1)]
    yield ()
    yield from ((x,) for x in alphabet)
    yield from itertools.product(alphabet, repeat=2)
    yield from itertools.product(alphabet, repeat=3)
    yield from itertools.product(alphabet, repeat=4)


def main():
    source = json.loads(SOURCE.read_text())
    results = []
    for witness in source["cases"]:
        strands = witness["strands"]
        base = tuple((int(g), int(s)) for g, s in witness["best_word"])
        base_poly, _ = run_profile(strands, base)
        candidates = []
        exact_conjugates = 0
        for conjugator in conjugators(strands):
            conjugator = tuple(conjugator)
            conjugate = conjugator + base + inverse(conjugator)
            conjugate_poly, _ = run_profile(strands, conjugate)
            exact = sp.expand(sparse_to_sympy(conjugate_poly) - sparse_to_sympy(base_poly)) == 0
            assert exact, (strands, conjugator)
            exact_conjugates += 1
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
        results.append({
            "strands": strands,
            "base_crossings": len(base),
            "conjugators_tested": exact_conjugates,
            "combined_presentations_tested": len(candidates),
            "best_candidate": best,
            "all_conjugates_exactly_preserve_closure_bracket": True,
            "candidate_objectives": candidates
        })
    payload = {
        "stage": 476,
        "status": "length_four_joint_conjugation_cyclic_cut_optimization_passed",
        "search": "All conjugators of length 0, 1, 2, 3, or 4; for each, every cyclic cut of x beta x^{-1}.",
        "objective_order": ["peak_total_support_terms", "peak_support_per_state",
                            "peak_coefficient_bits", "peak_live_states",
                            "shorter_word", "shorter_conjugator", "lexicographic_tiebreak"],
        "cases": results,
        "checks": {
            "all_three_witnesses_tested": len(results) == 3,
            "all_conjugates_match_base_exactly": all(x["all_conjugates_exactly_preserve_closure_bracket"] for x in results),
            "all_cyclic_cuts_included": all(x["combined_presentations_tested"] ==
                sum(c["word_length"] for c in x["candidate_objectives"] if c["cyclic_shift"] == 0) for x in results),
            "joint_best_no_worse_than_base": all(tuple(x["best_candidate"]["objective"]) <=
                tuple(next(c["objective"] for c in x["candidate_objectives"] if c["conjugator"] == [] and c["cyclic_shift"] == 0)) for x in results)
        },
        "interpretation": [
            "This finite search exhausts conjugators of length at most four in the standard generators and combines each with all cyclic cuts.",
            "The exact closure bracket is checked for each conjugator before its cyclic cuts are profiled; cyclic cuts preserve the closure bracket by conjugation.",
            "The best objective is optimal within this finite candidate set only.",
            "This is a preprocessing heuristic, not a solution to the general equivalence problem for braid closures.",
            "The search is exhaustive only through conjugator length four in the chosen Artin generators; it is not global over the braid group."
        ],
        "conjugator_lengths_tested": [0, 1, 2, 3, 4],
        "source_certificate": "certificados/borromean_stage470_adversarial_laurent_search.json",
        "verifier": "scripts/borromean_stage476_length_four_conjugation_optimizer.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    (ROOT / "certificados/borromean_stage476_length_four_conjugation_optimizer.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    for item in results:
        print(f"n={item['strands']} conjugators={item['conjugators_tested']} "
              f"presentations={item['combined_presentations_tested']} "
              f"best={item['best_candidate']['objective']} "
              f"x={item['best_candidate']['conjugator']} shift={item['best_candidate']['cyclic_shift']} exact=True")
    print("Stage 476: PASS")


if __name__ == "__main__":
    main()
