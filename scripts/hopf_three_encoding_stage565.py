#!/usr/bin/env python3
"""Stage 565: cross-check braid, signed Gauss, and rotation-map encodings.

The verifier checks a fixed positive Hopf fixture and crossing-free controls.
It does not infer arbitrary isotopy from these finite encodings.
"""
from __future__ import annotations

import json
from pathlib import Path

import hopf_combinatorial_map_stage563 as hopf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "certificados/hopf_three_encoding_stage565.json"

# Braid generators are (one-based generator index, sign). For B_2, sigma_1
# positive means the left-position strand passes over the right-position strand.
HOPF_BRAID = ((1, 1), (1, 1))
HOPF_CROSSING_LABELS = ("X", "Y")
MAP_REPRESENTATIVES = (("a", "C"), ("b", "D"))
MAP_COMPONENT_LABELS = ("K1", "K2")


def braid_to_gauss(strands: int, word):
    positions = list(range(strands))  # position -> initial strand label
    events = {strand: [] for strand in range(strands)}
    crossing_signs = {}
    for index, (generator, sign) in enumerate(word, start=1):
        left_position = generator - 1
        assert sign in (-1, 1)
        assert 0 <= left_position < strands - 1
        left, right = positions[left_position:left_position + 2]
        crossing = f"C{index}"
        crossing_signs[crossing] = sign
        # Explicit convention: positive generator = left strand over.
        over_strand, under_strand = (left, right) if sign == 1 else (right, left)
        events[over_strand].append({"crossing": crossing, "encounter": "O", "sign": sign})
        events[under_strand].append({"crossing": crossing, "encounter": "U", "sign": sign})
        positions[left_position], positions[left_position + 1] = right, left

    endpoint = [None] * strands  # initial strand -> final position
    for final_position, initial_strand in enumerate(positions):
        endpoint[initial_strand] = final_position

    cycles, seen = [], set()
    for start in range(strands):
        if start in seen:
            continue
        cycle, current = [], start
        while current not in seen:
            seen.add(current)
            cycle.append(current)
            current = endpoint[current]
        assert current == start
        cycles.append(cycle)

    # A closed braid component is the union of strands in one endpoint cycle.
    words_by_component = []
    for cycle in cycles:
        merged = []
        for strand in cycle:
            merged.extend(events[strand])
        words_by_component.append(merged)
    return endpoint, cycles, crossing_signs, words_by_component


def map_to_gauss():
    darts = hopf.DARTS
    hopf.validate_involution(hopf.ALPHA, darts, "alpha")
    hopf.validate_involution(hopf.TAU, darts, "tau")
    hopf.validate_permutation(hopf.SIGMA, darts, "sigma")
    rho = {d: hopf.TAU[hopf.ALPHA[d]] for d in darts}
    cycles = hopf.permutation_cycles(rho, darts)
    cycle_sets = {frozenset(c) for c in cycles}
    assert {frozenset(hopf.ALPHA[d] for d in c) for c in cycles} == cycle_sets

    result = []
    for component_index, representative in enumerate(MAP_REPRESENTATIVES):
        rep = list(representative)
        assert all(d in darts for d in rep)
        assert all(rho[rep[i]] == rep[(i + 1) % len(rep)] for i in range(len(rep)))
        encounters = []
        for vertex, vertex_darts in hopf.VERTEX_DARTS.items():
            local = [d for d in rep if d in vertex_darts]
            assert len(local) == 1
            d = local[0]
            pair = frozenset((d, hopf.TAU[d]))
            role = "O" if pair == hopf.OVER_PAIRS[vertex] else "U"
            encounters.append({
                "crossing": vertex,
                "encounter": role,
                "sign": 1,  # inherited from the positive-braid calibration in Stage 513
            })
        result.append(encounters)
    return result


def canonical_gauss(words):
    return [
        [(event["crossing"], event["encounter"], event["sign"]) for event in word]
        for word in words
    ]


def validate_crossingless_braid(strands: int, expected_components: int):
    endpoint, cycles, signs, words = braid_to_gauss(strands, ())
    assert endpoint == list(range(strands))
    assert len(cycles) == expected_components
    assert len(signs) == 0
    assert all(not word for word in words)
    return len(cycles), words


def main():
    endpoint, braid_cycles, braid_signs, braid_words = braid_to_gauss(2, HOPF_BRAID)
    assert endpoint == [0, 1]
    assert braid_cycles == [[0], [1]]
    assert braid_signs == {"C1": 1, "C2": 1}
    assert len(braid_words) == 2

    # Normalize braid crossing labels to the map's vertex labels.
    braid_words_normalized = []
    for word in braid_words:
        braid_words_normalized.append([
            {
                **event,
                "crossing": HOPF_CROSSING_LABELS[int(event["crossing"][1:]) - 1],
            }
            for event in word
        ])

    map_words = map_to_gauss()
    assert canonical_gauss(braid_words_normalized) == canonical_gauss(map_words)
    expected = [
        [("X", "O", 1), ("Y", "U", 1)],
        [("X", "U", 1), ("Y", "O", 1)],
    ]
    assert canonical_gauss(map_words) == expected

    unknot_components, unknot_words = validate_crossingless_braid(1, 1)
    unlink_components, unlink_words = validate_crossingless_braid(2, 2)
    assert unknot_components == 1 and len(unknot_words) == 1
    assert unlink_components == 2 and len(unlink_words) == 2

    # Empty crossing data must not be confused with the empty link itself.
    empty_endpoint, empty_cycles, empty_signs, empty_words = braid_to_gauss(0, ())
    assert empty_endpoint == [] and empty_cycles == [] and empty_signs == {}
    assert empty_words == []

    payload = {
        "stage": 565,
        "status": "braid_gauss_rotation_map_cross_check_passed",
        "conventions": {
            "braid": "For positive sigma_1, the left-position strand passes over the right-position strand.",
            "gauss": "Each crossing occurs once as O and once as U, with the same crossing sign on both encounters.",
            "map": "rho=tau o alpha; representatives are (a,C) and (b,D); over-pairs are inherited from Stage 563.",
            "sign_calibration": "Both Hopf crossings are positive under the Stage 513 positive-braid convention."
        },
        "hopf": {
            "braid_word": ["sigma_1", "sigma_1"],
            "endpoint_permutation": endpoint,
            "component_cycles_zero_based": braid_cycles,
            "crossing_signs": braid_signs,
            "gauss_words_from_braid": braid_words_normalized,
            "gauss_words_from_map": map_words,
            "map_component_representatives": {
                "K1": list(MAP_REPRESENTATIVES[0]),
                "K2": list(MAP_REPRESENTATIVES[1])
            },
            "cross_check": True,
            "linking_number": 1
        },
        "crossing_free_controls": {
            "unknot": {
                "braid_strands": 1,
                "braid_word": [],
                "crossings": 0,
                "components": 1,
                "gauss_words": [[]]
            },
            "unlink_2": {
                "braid_strands": 2,
                "braid_word": [],
                "crossings": 0,
                "components": 2,
                "gauss_words": [[], []]
            },
            "empty_link": {
                "braid_strands": 0,
                "braid_word": [],
                "crossings": 0,
                "components": 0,
                "gauss_words": []
            }
        },
        "limitations": [
            "The verifier checks fixed, explicitly specified examples; it is not a general parser for braid words or arbitrary rotation systems.",
            "The map-to-sign assignment uses the positive-braid calibration inherited from Stage 513; a rotation system alone does not determine crossing signs.",
            "Equality of these encodings for this fixture is a consistency certificate, not a general theorem that Gauss data classify links.",
            "No general Reidemeister equivalence or ambient isotopy decision procedure is implemented."
        ],
        "verifier": "scripts/hopf_three_encoding_stage565.py"
    }
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Positive Hopf braid closure has two components: PASS")
    print("Braid-derived signed Gauss words match map-derived words: PASS")
    print("Both crossings are positive; each appears once over and once under: PASS")
    print("Unknot: empty 1-strand braid gives one component: PASS")
    print("Two-component unlink: empty 2-strand braid gives two components: PASS")
    print("Empty link remains distinct from crossing-free nonempty links: PASS")
    print("Stage 565: PASS")


if __name__ == "__main__":
    main()

# The committed JSON certificate is independently checked by the Stage 565 workflow.
