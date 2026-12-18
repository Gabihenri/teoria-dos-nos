#!/usr/bin/env python3
"""Verify the source-grounded crossing-role and move-count ledger for G2, L=3.

No planar rotation, over/under data, PD code, or ambient isotopy is certified.
"""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "g2_l3_crossing_role_ledger.json"


def load_data(path=DATA):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def verify(data=None):
    data = load_data() if data is None else data
    initial = data["initial_crossings"]
    clasp = initial["clasp"]
    residual = initial["residual"]
    if len(clasp) != 4 or len(set(clasp)) != 4:
        raise AssertionError("four distinct clasp crossing roles required")
    if residual != ["z1", "z2", "z3"] or len(set(residual)) != 3:
        raise AssertionError("L=3 residual crossings must be z1,z2,z3")
    if set(clasp) & set(residual):
        raise AssertionError("clasp and residual crossing roles must be disjoint")
    moves = data["moves"]
    expected = [
        ("R3", "z1", 0), ("R3", "z3", 0),
        ("R1", "z1", -1), ("R1", "z3", -1),
        ("R2", None, 2),
    ]
    actual = []
    for move in moves:
        crossing = move.get("crossing")
        actual.append((move["type"], crossing, move["delta_crossings"]))
    if actual != expected:
        raise AssertionError("move sequence/role/count does not match the textual G2 description")
    if moves[0]["crossing"] == moves[1]["crossing"]:
        raise AssertionError("the two terminal crossings must be distinct")
    if moves[4]["signs"] != ["s", "-s"] or len(moves[4]["crossings"]) != 2:
        raise AssertionError("R2 must insert two crossings with signs (s,-s)")
    states = {state["id"]: state for state in data["states"]}
    if [states[k]["total"] for k in ("A", "B", "C", "D")] != [7, 7, 5, 7]:
        raise AssertionError("crossing totals must be 7,7,5,7")
    for state in states.values():
        if state["total"] != state["clasp_count"] + state["residual_count"]:
            raise AssertionError(f"state {state['id']}: inconsistent crossing total")
    if states["C"]["residual_survivors"] != ["z2"]:
        raise AssertionError("only the middle residual crossing should survive the two R1 removals")
    if set(states["D"]["residual_survivors"]) != {"z2", "r_s", "r_minus_s"}:
        raise AssertionError("final residual block must contain z2 and the R2 pair")
    reindex = data["reindexing_audit"]
    if reindex["figure_word_L3"] != list(reversed(reindex["textual_word"])):
        raise AssertionError("figure and textual residual words are not reversals")
    if reindex["coordinate_direction_identified"]:
        raise AssertionError("coordinate direction remains unresolved in this stage")
    return {
        "initial_crossings": 7,
        "moves": ["R3", "R3", "R1", "R1", "R2"],
        "crossing_counts": [7, 7, 5, 7],
        "surviving_middle_crossing": "z2",
        "figure_text_word_relation": "reversal",
        "planar_diagram_certified": False,
        "status": "crossing-role ledger only",
    }


if __name__ == "__main__":
    print(verify())
