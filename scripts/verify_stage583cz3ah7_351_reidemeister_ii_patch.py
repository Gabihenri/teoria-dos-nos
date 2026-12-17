#!/usr/bin/env python3
"""AH.7.351: canonical local Reidemeister-II tangle rewrite.

A disk patch with four labelled boundary terminals; not a global rewrite engine.
"""


def parallel_two_strand_patch():
    return {"boundary_terminals": ["A0", "A1", "B0", "B1"],
            "strands": {"A": ["A0", "A1"], "B": ["B0", "B1"]},
            "crossings": [], "over_strands": {}}


def r2_bigoned_patch():
    return {"boundary_terminals": ["A0", "A1", "B0", "B1"],
            "strands": {"A": ["A0", "X", "Y", "A1"],
                        "B": ["B0", "X", "Y", "B1"]},
            "crossings": ["X", "Y"], "over_strands": {"X": "A", "Y": "B"}}


def validate_r2_patch(patch):
    if patch["boundary_terminals"] != ["A0", "A1", "B0", "B1"]:
        raise ValueError("unexpected boundary terminal order")
    strands = patch["strands"]
    if set(strands) != {"A", "B"}:
        raise ValueError("patch must contain exactly strands A and B")
    if strands["A"][0] != "A0" or strands["A"][-1] != "A1":
        raise ValueError("strand A must preserve its labelled boundary endpoints")
    if strands["B"][0] != "B0" or strands["B"][-1] != "B1":
        raise ValueError("strand B must preserve its labelled boundary endpoints")
    if patch["crossings"] == []:
        if strands != {"A": ["A0", "A1"], "B": ["B0", "B1"]} or patch["over_strands"] != {}:
            raise ValueError("crossing-free patch must be two direct boundary arcs")
        count = 0
    else:
        if patch["crossings"] != ["X", "Y"]:
            raise ValueError("R2 patch must contain exactly ordered crossings X and Y")
        if strands["A"] != ["A0", "X", "Y", "A1"] or strands["B"] != ["B0", "X", "Y", "B1"]:
            raise ValueError("both strands must encounter X then Y")
        if patch["over_strands"] != {"X": "A", "Y": "B"}:
            raise ValueError("R2 cancellation requires opposite over/under choices")
        count = 2
    return {"crossings": count, "strands": 2,
            "boundary_pairing": [["A0", "A1"], ["B0", "B1"]]}


def insert_r2_bigoned(patch):
    if patch != parallel_two_strand_patch():
        raise ValueError("R2 insertion expects the canonical crossing-free patch")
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
    p, b = validate_r2_patch(plain), validate_r2_patch(bigon)
    restored = remove_r2_bigoned(bigon)
    assert restored == plain and p["boundary_pairing"] == b["boundary_pairing"]
    assert p["strands"] == b["strands"] == 2
    assert (p["crossings"], b["crossings"]) == (0, 2)
    return {"plain": p, "after_r2": b, "inverse_restores_exact_input": restored == plain,
            "over_under_reversal": {"X": "A over B", "Y": "B over A"},
            "scope": "Canonical local R2 disk patch only; not a global rewrite engine or arbitrary-neighborhood recognizer."}


if __name__ == "__main__":
    print(verify())
