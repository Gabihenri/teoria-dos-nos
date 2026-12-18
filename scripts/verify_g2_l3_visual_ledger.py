#!/usr/bin/env python3
"""Check only the source-grounded crossing-count ledger for G2, L=3.

This deliberately does not certify a planar embedding, PD code, or isotopy.
"""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "g2_l3_visual_ledger.json"


def load_ledger(path=DATA):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def verify(ledger=None):
    ledger = load_ledger() if ledger is None else ledger
    states = {item["id"]: item for item in ledger["states"]}
    transitions = ledger["transitions"]
    if set(states) != {"A", "B", "C", "D"}:
        raise AssertionError("ledger must contain exactly states A, B, C, D")
    if ledger["conventions"]["crossing_ids_assigned"]:
        raise AssertionError("no independent crossing IDs have been assigned")
    if ledger["conventions"]["planar_rotation_transcribed"]:
        raise AssertionError("planar rotation is not yet independently transcribed")
    if ledger["conventions"]["over_under_transcribed"]:
        raise AssertionError("over/under data is not yet independently transcribed")
    if ledger["conventions"]["pd_code_assigned"]:
        raise AssertionError("no independent PD code is available")
    for state in states.values():
        if state["total_crossings"] != state["clasp_crossings"] + state["residual_crossings"]:
            raise AssertionError(f"{state['id']}: inconsistent crossing total")
    expected = [
        ("A", "B", ["R3", "R3"], 0),
        ("B", "C", ["R1", "R1"], -2),
        ("C", "D", ["R2"], 2),
    ]
    actual = [(t["from"], t["to"], t["moves"], t["crossing_count_change"]) for t in transitions]
    if actual != expected:
        raise AssertionError("transition ledger differs from source-grounded move sequence")
    for transition in transitions:
        before = states[transition["from"]]["total_crossings"]
        after = states[transition["to"]]["total_crossings"]
        if after - before != transition["crossing_count_change"]:
            raise AssertionError("crossing-count change does not match endpoint states")
    if [states[k]["total_crossings"] for k in ("A", "B", "C", "D")] != [7, 7, 5, 7]:
        raise AssertionError("L=3 crossing counts must be 7 -> 7 -> 5 -> 7")
    if ledger["textual_claims"]["R2_signs"] != ["s", "-s"]:
        raise AssertionError("R2 sign pair must be (s, -s)")
    if ledger["textual_claims"]["final_residual_word"] != ["s", "s", "-s"]:
        raise AssertionError("reindexed L=3 residual word must be (s,s,-s)")
    return {
        "states": 4,
        "crossing_counts": [7, 7, 5, 7],
        "move_sequence": ["2xR3", "2xR1", "R2"],
        "independent_PD": False,
        "geometric_isotopy_certified": False,
        "status": "source-grounded bookkeeping only",
    }


if __name__ == "__main__":
    print(verify())
