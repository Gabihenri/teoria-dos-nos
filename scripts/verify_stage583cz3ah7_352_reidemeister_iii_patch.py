#!/usr/bin/env python3
"""AH.7.352: canonical local Reidemeister-III patch rewrite.

The patch has three labelled strands and three pairwise crossings. This is a
finite canonical disk model, not a general R3 recognizer or map rewrite engine.
"""

BOUNDARY = ["A0", "A1", "B0", "B1", "C0", "C1"]
CROSSING_PAIRS = {"X": ("A", "B"), "Y": ("A", "C"), "Z": ("B", "C")}
OVER_STRANDS = {"X": "A", "Y": "A", "Z": "B"}


def r3_before_patch():
    return {
        "boundary_terminals": BOUNDARY.copy(),
        "strands": {
            "A": ["A0", "X", "Y", "A1"],
            "B": ["B0", "X", "Z", "B1"],
            "C": ["C0", "Y", "Z", "C1"],
        },
        "crossings": ["X", "Y", "Z"],
        "crossing_pairs": CROSSING_PAIRS.copy(),
        "over_strands": OVER_STRANDS.copy(),
    }


def r3_after_patch():
    return {
        "boundary_terminals": BOUNDARY.copy(),
        "strands": {
            "A": ["A0", "Y", "X", "A1"],
            "B": ["B0", "Z", "X", "B1"],
            "C": ["C0", "Z", "Y", "C1"],
        },
        "crossings": ["X", "Y", "Z"],
        "crossing_pairs": CROSSING_PAIRS.copy(),
        "over_strands": OVER_STRANDS.copy(),
    }


def validate_r3_patch(patch):
    if patch["boundary_terminals"] != BOUNDARY:
        raise ValueError("unexpected R3 boundary terminal order")
    if patch["crossings"] != ["X", "Y", "Z"]:
        raise ValueError("R3 patch must contain exactly crossings X, Y, Z")
    if patch["crossing_pairs"] != CROSSING_PAIRS:
        raise ValueError("each crossing must join its prescribed strand pair")
    if patch["over_strands"] != OVER_STRANDS:
        raise ValueError("R3 patch must preserve the prescribed over/under relation")

    strands = patch["strands"]
    if set(strands) != {"A", "B", "C"}:
        raise ValueError("patch must contain exactly strands A, B, C")
    expected_incidence = {"A": {"X", "Y"}, "B": {"X", "Z"}, "C": {"Y", "Z"}}
    for strand, terminals in (("A", ("A0", "A1")),
                              ("B", ("B0", "B1")),
                              ("C", ("C0", "C1"))):
        path = strands[strand]
        if path[0] != terminals[0] or path[-1] != terminals[1]:
            raise ValueError(f"strand {strand} must preserve its labelled boundary endpoints")
        if len(path) != 4 or set(path[1:-1]) != expected_incidence[strand]:
            raise ValueError(f"strand {strand} must encounter its two prescribed crossings")

    orders = {strand: tuple(path[1:-1]) for strand, path in strands.items()}
    valid_orders = {
        ("X", "Y"): {"A": ("X", "Y"), "B": ("X", "Z"), "C": ("Y", "Z")},
        ("Y", "X"): {"A": ("Y", "X"), "B": ("Z", "X"), "C": ("Z", "Y")},
    }
    if orders not in valid_orders.values():
        raise ValueError("strand crossing orders are neither canonical R3 side")
    return {
        "strands": 3,
        "crossings": 3,
        "boundary_pairing": [["A0", "A1"], ["B0", "B1"], ["C0", "C1"]],
        "crossing_pairs": {k: list(v) for k, v in CROSSING_PAIRS.items()},
        "over_strands": OVER_STRANDS.copy(),
        "orders": {k: list(v) for k, v in orders.items()},
    }


def apply_r3(patch):
    if patch == r3_before_patch():
        result = r3_after_patch()
    elif patch == r3_after_patch():
        result = r3_before_patch()
    else:
        raise ValueError("R3 rewrite expects one of the two canonical disk patches")
    validate_r3_patch(result)
    return result


def verify():
    before = r3_before_patch()
    after = apply_r3(before)
    before_stats = validate_r3_patch(before)
    after_stats = validate_r3_patch(after)
    restored = apply_r3(after)
    assert restored == before
    for key in ("strands", "crossings", "boundary_pairing", "crossing_pairs", "over_strands"):
        assert before_stats[key] == after_stats[key]
    assert before_stats["orders"] != after_stats["orders"]
    return {
        "before": before_stats,
        "after": after_stats,
        "inverse_restores_exact_input": restored == before,
        "preserved": ["three strands", "three pairwise crossings", "boundary pairing",
                      "crossing incidence", "over/under relation"],
        "changed": "the order of the two crossings along each strand",
        "scope": "Canonical local R3 disk patch only; not a general recognizer or global combinatorial-map rewrite.",
    }


if __name__ == "__main__":
    print(verify())
