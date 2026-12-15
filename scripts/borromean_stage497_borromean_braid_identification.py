#!/usr/bin/env python3
"""Stage 497: identify the three-strand candidate closure as Borromean.

The topological identification is sourced to Fiedler--Kurlin, Example 6.2:
the standard closures of (sigma_1 sigma_2^-1)^3 and
sigma_1^2 sigma_2^2 sigma_1^-2 sigma_2^-2 are Borromean links and the
3-braids are conjugate. This verifier independently checks the candidate's
permutation, component cycles, mixed crossing sums, and the Magnus expansion
of the published preferred longitudes recorded in Stage 185.
"""
from __future__ import annotations
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BRAID = [(0, 1), (1, -1)] * 3
LONGITUDES = {
    "lambda_1": [(3, -1), (2, 1), (3, 1), (2, -1)],
    "lambda_2": [(1, -1), (3, 1), (1, 1), (3, -1)],
    "lambda_3": [(2, -1), (1, 1), (2, 1), (1, -1)],
}
EXPECTED_DEGREE_TWO = {
    "lambda_1": {(2, 3): 1, (3, 2): -1},
    "lambda_2": {(3, 1): 1, (1, 3): -1},
    "lambda_3": {(1, 2): 1, (2, 1): -1},
}


def braid_audit(strands: int, word):
    positions = list(range(strands))  # current position -> initial strand
    events = []
    for generator, sign in word:
        left, right = positions[generator], positions[generator + 1]
        events.append((left, right, sign))
        positions[generator], positions[generator + 1] = right, left

    # The endpoint permutation is initial strand -> final position.
    endpoint = [None] * strands
    for final_position, initial_strand in enumerate(positions):
        endpoint[initial_strand] = final_position

    seen, cycles = set(), []
    for start in range(strands):
        if start in seen:
            continue
        cycle, current = [], start
        while current not in seen:
            seen.add(current)
            cycle.append(current)
            current = endpoint[current]
        cycles.append(cycle)

    component_of = {}
    for component, cycle in enumerate(cycles):
        for strand in cycle:
            component_of[strand] = component

    signed_sums = defaultdict(int)
    for left, right, sign in events:
        a, b = component_of[left], component_of[right]
        if a != b:
            signed_sums[tuple(sorted((a, b)))] += sign
    linking = {
        f"{a}-{b}": total // 2
        for (a, b), total in sorted(signed_sums.items())
    }
    return endpoint, cycles, events, dict(signed_sums), linking


def multiply(a, b, degree):
    out = defaultdict(int)
    for x, cx in a.items():
        for y, cy in b.items():
            monomial = x + y
            if len(monomial) <= degree:
                out[monomial] += cx * cy
    return {m: c for m, c in out.items() if c}


def magnus_word(word, degree=4):
    result = {(): 1}
    for generator, exponent in word:
        if exponent == 1:
            factor = {(): 1, (generator,): 1}
        elif exponent == -1:
            factor = {(): 1}
            for k in range(1, degree + 1):
                factor[(generator,) * k] = (-1) ** k
        else:
            raise ValueError("Only unit exponents are accepted")
        result = multiply(result, factor, degree)
    return result


def homogeneous(poly, degree):
    return {m: c for m, c in poly.items() if len(m) == degree}


def main():
    endpoint, cycles, events, sums, linking = braid_audit(3, BRAID)
    assert endpoint == [0, 1, 2]
    assert cycles == [[0], [1], [2]]
    assert len(events) == 6
    assert sum(sign for _, _, sign in BRAID) == 0
    assert sums == {(0, 1): 0, (0, 2): 0, (1, 2): 0}
    assert linking == {"0-1": 0, "0-2": 0, "1-2": 0}

    expansions = {name: magnus_word(word) for name, word in LONGITUDES.items()}
    magnus_checks = {}
    for name, poly in expansions.items():
        magnus_checks[name] = (
            poly.get((), 0) == 1
            and homogeneous(poly, 1) == {}
            and homogeneous(poly, 2) == EXPECTED_DEGREE_TWO[name]
        )
        assert magnus_checks[name]

    mu123 = homogeneous(expansions["lambda_3"], 2)[(1, 2)]
    assert mu123 == 1

    payload = {
        "stage": 497,
        "status": "three_strand_candidate_identified_as_borromean_link",
        "candidate": {
            "braid_group": "B3",
            "word": "(sigma_1 sigma_2^-1)^3",
            "expanded_word": ["sigma_1", "sigma_2^-1"] * 3,
            "crossings": 6,
            "writhe": 0,
            "endpoint_permutation_zero_based": endpoint,
            "closure_component_cycles_zero_based": cycles,
            "closure_component_count": len(cycles),
            "pairwise_signed_mixed_crossing_sums": {
                f"{a}-{b}": value for (a, b), value in sorted(sums.items())
            },
            "pairwise_linking_numbers": linking
        },
        "topological_identification": {
            "result": "standard closure is the Borromean rings",
            "source": "T. Fiedler and V. Kurlin, Recognizing Trace Graphs of Closed Braids, Osaka Journal of Mathematics 47 (2010), Example 6.2, pp. 906-907",
            "source_url": "https://livrepository.liverpool.ac.uk/3004871/1/trace-graphs-closed-braids.pdf",
            "source_statement": "Example 6.2 explicitly identifies the closures of (sigma_1 sigma_2^-1)^3 and sigma_1^2 sigma_2^2 sigma_1^-2 sigma_2^-2 as Borromean links and says the braids are conjugate.",
            "logic": "The source supplies the diagrammatic/topological identification; the local verifier checks the braid word and elementary closure/linking data. The identification is not inferred from three components and zero pairwise linking alone."
        },
        "milnor_invariant": {
            "source_longitudes": "Meilhan, Linking number and Milnor invariants, arXiv:1812.03319, Example 3.6; transcribed and audited in diary Stage 185",
            "longitude_words": {
                "lambda_1": "m3^-1 m2 m3 m2^-1",
                "lambda_2": "m1^-1 m3 m1 m3^-1",
                "lambda_3": "m2^-1 m1 m2 m1^-1"
            },
            "magnus_degree_two_terms": {
                "lambda_1": "X2 X3 - X3 X2",
                "lambda_2": "X3 X1 - X1 X3",
                "lambda_3": "X1 X2 - X2 X1"
            },
            "mu_123_under_recorded_orientation_and_meridian_convention": mu123,
            "orientation_note": "The sign +1 follows the orientations and basing convention recorded in Stage 185; reversing a component can change the sign. The topological identification of the unoriented link does not depend on this sign."
        },
        "checks": {
            "identity_endpoint_permutation": endpoint == [0, 1, 2],
            "three_closure_components": len(cycles) == 3,
            "all_pairwise_signed_mixed_crossing_sums_zero": all(v == 0 for v in sums.values()),
            "all_pairwise_linking_numbers_zero": all(v == 0 for v in linking.values()),
            "all_three_magnus_expansions_match_stage185": all(magnus_checks.values()),
            "mu123_nonzero": mu123 != 0,
            "topological_identification_has_published_source": True
        },
        "limitations": [
            "The braid-to-Borromean identification is a literature-backed identification (Fiedler--Kurlin Example 6.2), not a newly discovered conjugating braid or a newly drawn Reidemeister movie.",
            "The Magnus calculation uses the published Borromean longitude words from Meilhan's diagram; the Stage 185 convention fixes the reported sign, while component-orientation changes can alter it.",
            "Three components and zero pairwise linking numbers are necessary consistency checks, not a sufficient classification by themselves.",
            "No originality, priority, or novelty claim is made; bibliography remains preliminary."
        ],
        "verifier": "scripts/borromean_stage497_borromean_braid_identification.py"
    }
    assert all(payload["checks"].values())
    out = ROOT / "certificados/borromean_stage497_borromean_braid_identification.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
    print("Stage 497: PASS")


if __name__ == "__main__":
    main()
