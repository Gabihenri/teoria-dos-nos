#!/usr/bin/env python3
"""Stage 495: audit the number of components in braid closures used as Borromean witnesses."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

WITNESSES = {
    "stage470_n2": (2, [
        (0, 1), (0, 1), (0, 1), (0, 1), (0, 1), (0, 1), (0, 1), (0, 1),
        (0, 1), (0, 1), (0, 1), (0, 1), (0, 1), (0, 1), (0, 1),
        (0, -1), (0, -1), (0, -1), (0, -1), (0, 1), (0, -1), (0, -1),
        (0, 1), (0, -1), (0, 1), (0, 1), (0, -1), (0, 1), (0, -1),
        (0, 1), (0, -1), (0, -1)
    ]),
    "stage470_n3": (3, [
        (0, 1), (1, -1), (0, 1), (0, -1), (0, 1), (1, -1), (0, 1), (1, 1),
        (0, -1), (1, -1), (1, -1), (0, 1), (0, 1), (0, 1), (1, 1), (0, -1),
        (0, -1), (1, 1), (0, -1), (0, -1), (1, -1), (1, -1), (0, 1), (1, -1)
    ]),
    "stage470_n4": (4, [
        (0, 1), (1, 1), (2, -1), (1, 1), (0, 1), (0, 1), (2, 1), (1, -1),
        (0, -1), (0, 1), (1, -1), (0, 1), (2, 1), (0, 1), (1, 1), (0, -1)
    ]),
    "three_strand_reference_candidate": (3, [(0, 1), (1, -1)] * 3)
}


def closure_components(strands, word):
    permutation = list(range(strands))
    for generator, _sign in word:
        permutation[generator], permutation[generator + 1] = (
            permutation[generator + 1], permutation[generator]
        )
    seen, cycles = set(), []
    for start in range(strands):
        if start in seen:
            continue
        cycle, current = [], start
        while current not in seen:
            seen.add(current)
            cycle.append(current)
            current = permutation[current]
        cycles.append(cycle)
    return permutation, cycles


def pairwise_linking_numbers(strands, word):
    permutation = list(range(strands))
    crossings = []
    for generator, sign in word:
        left, right = permutation[generator], permutation[generator + 1]
        crossings.append((left, right, sign))
        permutation[generator], permutation[generator + 1] = right, left
    inverse = [None] * strands
    for position, initial_strand in enumerate(permutation):
        inverse[initial_strand] = position
    seen, cycles = set(), []
    for start in range(strands):
        if start in seen:
            continue
        cycle, current = [], start
        while current not in seen:
            seen.add(current)
            cycle.append(current)
            current = inverse[current]
        cycles.append(cycle)
    component_of = {strand: component for component, cycle in enumerate(cycles)
                    for strand in cycle}
    signed_sums = {}
    for left, right, sign in crossings:
        a, b = component_of[left], component_of[right]
        if a != b:
            key = tuple(sorted((a, b)))
            signed_sums[key] = signed_sums.get(key, 0) + sign
    return {f"{a}-{b}": total // 2
            for (a, b), total in sorted(signed_sums.items())}


def main():
    results = {}
    for name, (strands, word) in WITNESSES.items():
        permutation, cycles = closure_components(strands, word)
        results[name] = {
            "strands": strands,
            "crossings": len(word),
            "permutation_zero_based": permutation,
            "closure_component_cycles_zero_based": cycles,
            "closure_component_count": len(cycles),
            "writhe": sum(sign for _generator, sign in word),
            "pairwise_linking_numbers": pairwise_linking_numbers(strands, word)
        }

    assert results["stage470_n2"]["closure_component_count"] == 2
    assert results["stage470_n3"]["closure_component_count"] == 1
    assert results["stage470_n4"]["closure_component_count"] == 2
    assert results["three_strand_reference_candidate"]["closure_component_count"] == 3
    assert set(results["three_strand_reference_candidate"]["pairwise_linking_numbers"].values()) == {0}

    payload = {
        "stage": 495,
        "status": "braid_closure_component_count_audit_passed",
        "method": "The components of the standard braid closure are the cycles of the strand permutation; crossing signs do not affect the permutation.",
        "results": results,
        "conclusion": [
            "The Stage470 two-strand witness closes to 2 components.",
            "The Stage470 three-strand witness closes to 1 component.",
            "The Stage470 four-strand witness closes to 2 components.",
            "None of these three Stage470 witnesses has the 3 components required of the Borromean rings.",
            "The 4-strand base used in Stages 492-494 is therefore not a Borromean-rings braid representative; its Markov stabilizations preserve its 2-component closure."
        ],
        "scope_limitations": [
            "This audit determines component counts only, not the full link type of each closure.",
            "The 3-strand word (sigma_1 sigma_2^{-1})^3 is a 3-component comparison candidate with all three pairwise linking numbers zero; this certificate does not by itself prove it is the Borromean rings.",
            "Earlier bracket-width and Markov calculations remain valid for their actual braid closures, but must not be attributed to the Borromean rings without a corrected starting witness."
        ],
        "verifier": "scripts/borromean_stage495_closure_component_audit.py"
    }
    out = ROOT / "certificados/borromean_stage495_closure_component_audit.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
    print("Stage 495: PASS")


if __name__ == "__main__":
    main()
