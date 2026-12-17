#!/usr/bin/env python3
"""AH.7.350: canonical local Reidemeister-II tangle rewrite.

This is a disk patch with four labelled boundary terminals. It is deliberately
not a complete global plane-diagram rewrite engine.
"""


def parallel_two_strand_patch():
    return {
        "boundary_terminals": ["A0", "A1", "B0", "B1"],
        "strands": {"A": ["A0", "A1"], "B": ["B0", "B1"]},
        "crossings": [],
        "over_strands": {},
    }


def r2_bigoned_patch():
    return {
        "boundary_terminals": ["A0", "A1", "B0", "B1"],
        "strands": {"A": ["A0", "X", "Y", "A1"],
                    "B": ["B0", "X", "Y", "B1"]},
        "crossings": ["X", "Y"],
        # The overpassing branch switches from A at X to B at Y.
        "over_strands": {"X": "A", "Y": "B"},
    }


def validate_r2_patch(patch):
    terminals = patch["boundary_terminals"]
    if terminals != ["A0", "A1", "B0", "B1"]:
        raise ValueError("unexpected boundary terminal order")
    strands = patch["strands"]
    if set(strands) != {"A", "B"}:
        raise ValueError("patch must contain exactly strands A and B")
    if strands["A"][0] != "A0" or strands["A"][-1] != "A1":
        raise ValueError("strand A must preserve its labelled boundary endpoints")
    if strands["B"][0] != "B0" or strands["B"][-1] != "B1":
        raise ValueError("strand B must preserve its labelled boundary endpoints")
    crossings = patch["crossings"]
    if crossings == []:
        if strands != {"A": ["A0", "A1"], "B": ["B0", "B1"]}:
            raise ValueError("crossing-free patch must be two direct boundary arcs")
        if patch["over_strands"] != {}:
            raise ValueError("crossing-free patch cannot carry over/under data")
        return {"crossings": 0, "strands": 2, "boundary_pairing": [["A0", "A1"], ["B0", "B1"]]}
    if crossings != ["X", "Y"]:
        raise ValueError("R2 patch must contain exactly the ordered crossings X and Y")
    if strands["A"] != ["A0", "X", "Y", "A1"] or strands["B"] != ["B0", "X", "Y", "B1"]:
        raise ValueError("both strands must encounter X then Y in the canonical patch")
    if patch["over_strands"] != {"X": "A", "Y": "B"}:
        raise ValueError("R2 cancellation requires opposite over/under choices at X and Y")
    return {"crossings": 2, "strands": 2, "boundary_pairing": [["A0", "A1"], ["B0", "B1"]]}


def insert_r2_bigoned(patch):
    if patch != parallel_two_strand_patch():
        raise ValueError("R2 insertion expects the canonical crossing-free two-strand patch")
    result = r2_bigoned_patch()
    validate_r2_patch(result)
    return result


def remove_r2_bigoned(patch):
    if patch != r2_bigoned_patch():
        raise ValueError("R2 removal expects the canonical two-crossing bigon patch")
    result = parallel_two_strand_patch()
    validate_r2_patch(result)
    return result


def verify():
    plain = parallel_two_strand_patch()
    bigon = insert_r2_bigoned(plain)
    plain_stats = validate_r2_patch(plain)
    bigon_stats = validate_r2_patch(bigon)
    restored = remove_r2_bigoned(bigon)
    assert restored == plain
    assert plain_stats["boundary_pairing"] == bigon_stats["boundary_pairing"]
    assert plain_stats["strands"] == bigon_stats["strands"] == 2
    assert plain_stats["crossings"] == 0 and bigon_stats["crossings"] == 2
    return {
        "plain": plain_stats,
        "after_r2": bigon_stats,
        "inverse_restores_exact_input": restored == plain,
        "over_under_reversal": {"X": "A over B", "Y": "B over A"},
        "preserved": ["four labelled boundary terminals", "two strand arcs",
                      "boundary endpoint pairing"],
        "changed": {"crossing_count": [0, 2]},
        "scope": (
            "Canonical local R2 disk patch only. The code checks the tangle "
            "combinatorics and over/under reversal; it is not a global map "
            "rewrite engine or a recognizer for arbitrary R2 neighborhoods."
        ),
    }


if __name__ == "__main__":
    print(verify())
