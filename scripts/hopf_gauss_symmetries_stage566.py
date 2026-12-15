#!/usr/bin/env python3
"""Stage 566: basepoint, orientation-reversal, and mirror actions on signed Gauss data.

Conventions are inherited from Stage 565: crossing sign is shared by the O/U
occurrences. Reversing one component reverses its cyclic traversal and flips
the sign of each crossing with exactly one reversed branch. A planar mirror
flips every crossing sign but does not reverse traversal or O/U status.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "certificados/hopf_gauss_symmetries_stage566.json"

BASE = {
    "K1": [
        {"crossing": "X", "encounter": "O", "sign": 1},
        {"crossing": "Y", "encounter": "U", "sign": 1},
    ],
    "K2": [
        {"crossing": "X", "encounter": "U", "sign": 1},
        {"crossing": "Y", "encounter": "O", "sign": 1},
    ],
}
PARTICIPANTS = {"X": {"K1", "K2"}, "Y": {"K1", "K2"}}


def rotate(word, amount):
    if not word:
        return list(word)
    amount %= len(word)
    return list(word[amount:]) + list(word[:amount])


def event_key(event):
    return (event["crossing"], event["encounter"], event["sign"])


def canonical_cycle(word):
    if not word:
        return ()
    variants = [tuple(event_key(e) for e in rotate(word, i)) for i in range(len(word))]
    return min(variants)


def canonical_words(words):
    return {component: canonical_cycle(word) for component, word in sorted(words.items())}


def crossing_signs(words):
    signs = {}
    occurrences = {}
    for component, word in words.items():
        for event in word:
            crossing = event["crossing"]
            occurrences.setdefault(crossing, []).append((component, event["encounter"]))
            if crossing in signs:
                assert signs[crossing] == event["sign"]
            else:
                signs[crossing] = event["sign"]
    assert set(signs) == set(PARTICIPANTS)
    for crossing, entries in occurrences.items():
        assert len(entries) == 2
        assert {role for _, role in entries} == {"O", "U"}
        assert {component for component, _ in entries} == PARTICIPANTS[crossing]
    return signs


def linking_number(words, first="K1", second="K2"):
    signs = crossing_signs(words)
    crossings = [
        crossing for crossing, participants in PARTICIPANTS.items()
        if participants == {first, second}
    ]
    total = sum(signs[crossing] for crossing in crossings)
    assert total % 2 == 0
    return total // 2


def transform(words, reverse_components=frozenset(), mirror=False):
    reverse_components = set(reverse_components)
    result = {}
    for component, word in words.items():
        transformed = list(reversed(word)) if component in reverse_components else list(word)
        new_word = []
        for event in transformed:
            crossing = event["crossing"]
            exactly_one_branch_reversed = len(PARTICIPANTS[crossing] & reverse_components) == 1
            flip = bool(mirror) ^ exactly_one_branch_reversed
            new_word.append({
                **event,
                "sign": -event["sign"] if flip else event["sign"],
            })
        result[component] = new_word
    crossing_signs(result)
    return result


def main():
    assert linking_number(BASE) == 1
    base_canonical = canonical_words(BASE)

    # Every choice of starting encounter gives the same cyclic Gauss data.
    for component, word in BASE.items():
        for shift in range(len(word)):
            changed = {key: list(value) for key, value in BASE.items()}
            changed[component] = rotate(word, shift)
            assert canonical_words(changed) == base_canonical
            assert linking_number(changed) == 1

    reverse_k1 = transform(BASE, {"K1"})
    assert canonical_words(reverse_k1) != base_canonical
    assert linking_number(reverse_k1) == -1
    assert crossing_signs(reverse_k1) == {"X": -1, "Y": -1}
    assert [e["crossing"] for e in reverse_k1["K1"]] == ["Y", "X"]
    assert [e["crossing"] for e in reverse_k1["K2"]] == ["X", "Y"]

    reverse_both = transform(BASE, {"K1", "K2"})
    assert linking_number(reverse_both) == 1
    assert crossing_signs(reverse_both) == {"X": 1, "Y": 1}
    assert [e["crossing"] for e in reverse_both["K1"]] == ["Y", "X"]
    assert [e["crossing"] for e in reverse_both["K2"]] == ["Y", "X"]

    mirror = transform(BASE, mirror=True)
    assert linking_number(mirror) == -1
    assert crossing_signs(mirror) == {"X": -1, "Y": -1}
    assert canonical_words(mirror) != base_canonical
    assert {
        component: [e["encounter"] for e in word]
        for component, word in mirror.items()
    } == {
        component: [e["encounter"] for e in word]
        for component, word in BASE.items()
    }

    # Reversing one component and mirroring both flip the linking number,
    # but they are distinct transformations: the former reverses one
    # component's traversal; the latter preserves both traversals.
    assert [e["crossing"] for e in reverse_k1["K1"]] != [
        e["crossing"] for e in mirror["K1"]
    ]
    assert [e["crossing"] for e in reverse_k1["K2"]] == [
        e["crossing"] for e in mirror["K2"]
    ]
    assert [e["sign"] for e in reverse_k1["K2"]] == [
        e["sign"] for e in mirror["K2"]
    ]

    payload = {
        "stage": 566,
        "status": "signed_gauss_symmetry_actions_verified",
        "base_diagram": {
            "name": "positive_Hopf",
            "words": BASE,
            "linking_number": 1,
            "crossing_signs": {"X": 1, "Y": 1}
        },
        "transformations": {
            "basepoint_cyclic_shift": {
                "action": "cyclically rotate a component word without changing event data",
                "preserves_canonical_cyclic_words": True,
                "preserves_linking_number": 1
            },
            "reverse_K1": {
                "action": "reverse K1 traversal; flip each crossing sign with exactly one reversed branch",
                "words": reverse_k1,
                "crossing_signs": crossing_signs(reverse_k1),
                "linking_number": -1
            },
            "reverse_both": {
                "action": "reverse both component traversals; each intercomponent crossing has two reversed branches",
                "words": reverse_both,
                "crossing_signs": crossing_signs(reverse_both),
                "linking_number": 1
            },
            "planar_mirror": {
                "action": "flip all crossing signs; preserve component traversal and O/U encounters",
                "words": mirror,
                "crossing_signs": crossing_signs(mirror),
                "linking_number": -1
            }
        },
        "verified_distinctions": {
            "basepoint_change_is_representation_only": True,
            "reversing_both_components_preserves_linking_number": True,
            "reversing_one_component_changes_linking_number_sign": True,
            "mirror_changes_crossing_signs_and_linking_number_sign": True,
            "one_component_reversal_is_not_planar_mirror": True
        },
        "conventions_and_limits": [
            "Crossing signs use the determinant convention fixed in Stage 368 and calibrated for the positive Hopf braid in Stage 513.",
            "A crossing sign is shared by its over and under occurrences.",
            "Reversing a component reverses its cyclic word; at a crossing the sign flips exactly when one of its two branches is reversed.",
            "A planar reflection reverses the orientation of the projection plane and flips every crossing sign, while preserving over/under status.",
            "The fixture has two intercomponent crossings; self-crossing behavior is encoded by the branch-count rule but is not separately exercised here.",
            "These checks are finite transformation laws for the Hopf fixture, not a general isotopy classifier."
        ],
        "verifier": "scripts/hopf_gauss_symmetries_stage566.py"
    }
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Cyclic basepoint shifts preserve canonical Gauss words: PASS")
    print("Reversing one Hopf component reverses traversal and linking sign: PASS")
    print("Reversing both components preserves crossing signs and linking number: PASS")
    print("Planar mirror flips all crossing signs without reversing traversal: PASS")
    print("Single-component reversal distinguished from planar mirror: PASS")
    print("Stage 566: PASS")


if __name__ == "__main__":
    main()

# The committed Stage 566 certificate is checked independently by CI.
