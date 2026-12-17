#!/usr/bin/env python3
"""Validate bookkeeping and readiness of the G2, L=3 tangle transcription.

Default mode checks the source-level stage/move ledger. --require-complete
also requires an actual planar tangle transcription and therefore must fail
for the intentionally blank template. This is NOT a Reidemeister-move prover.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

EXPECTED_STAGES = [
    ("S0", "initial", 3),
    ("S1", "after_two_R3", 3),
    ("S2", "after_two_R1", 1),
    ("S3", "after_R2", 3),
]
EXPECTED_MOVES = [
    ("M1", "R3", 2, "S0", "S1"),
    ("M2", "R1", 2, "S1", "S2"),
    ("M3", "R2", 1, "S2", "S3"),
]


def validate(data: dict, require_complete: bool = False) -> list[str]:
    errors: list[str] = []
    stages = data.get("stages")
    if not isinstance(stages, list) or len(stages) != 4:
        return ["stages must contain exactly four entries"]

    by_id = {stage.get("id"): stage for stage in stages}
    if len(by_id) != len(stages):
        errors.append("stage IDs must be unique")

    sign = None
    for index, (sid, label, length) in enumerate(EXPECTED_STAGES):
        stage = by_id.get(sid)
        if stage is None:
            errors.append(f"missing stage {sid}")
            continue
        if stage.get("label") != label:
            errors.append(f"{sid}: unexpected label")
        word = stage.get("twist_word")
        if not isinstance(word, list) or len(word) != length:
            errors.append(f"{sid}: expected twist word length {length}")
            continue
        if index == 0:
            if word not in (["s"] * 3, ["-s"] * 3):
                errors.append("S0 must be homogeneous of length 3")
            else:
                sign = word[0]
        elif index == 1:
            if word != [sign] * 3:
                errors.append("S1 must preserve the initial homogeneous word")
        elif index == 2:
            if word != [sign]:
                errors.append("S2 must contain the single middle crossing")
        else:
            opposite = "-s" if sign == "s" else "s"
            if word.count(opposite) != 1 or word.count(sign) != 2:
                errors.append("S3 must contain exactly one opposite sign and two initial signs")

    moves = data.get("move_certificates", [])
    normalized = [
        (m.get("id"), m.get("type"), m.get("multiplicity"), m.get("from"), m.get("to"))
        for m in moves
    ]
    if normalized != EXPECTED_MOVES:
        errors.append("move ledger must be M1=2R3, M2=2R1, M3=1R2 with consecutive stages")

    # The blank template is intentionally not a geometric certificate.
    crossings = [c for stage in stages for c in stage.get("crossings", [])]
    complete = bool(crossings) and all(
        c.get("id") not in (None, "", "UNASSIGNED")
        and c.get("sign") in ("+", "-")
        and len(c.get("cyclic_half_edges", [])) == 4
        and c.get("over_strand") not in (None, "", "UNASSIGNED")
        and len(c.get("oriented_half_edges", [])) == 4
        and c.get("local_disk") not in (None, "", "UNASSIGNED")
        for c in crossings
    )
    moves_complete = all(
        m.get("verified") is True
        and len(m.get("support_disks", [])) == m.get("multiplicity")
        and m.get("boundary_fixed") is True
        for m in moves
    )
    if require_complete and not (complete and moves_complete):
        errors.append(
            "geometric certificate incomplete: crossing incidences and one support disk per move are required"
        )
    if not require_complete and (complete and moves_complete):
        # Even a filled ledger is not mathematically proven by this bookkeeping validator.
        pass
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "template",
        nargs="?",
        default="data/g2_L3_tangle_transcription.template.json",
    )
    parser.add_argument("--require-complete", action="store_true")
    args = parser.parse_args()
    data = json.loads(Path(args.template).read_text(encoding="utf-8"))
    errors = validate(data, args.require_complete)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("PASS: source-level G2 L=3 stage and move bookkeeping is consistent")
    if not args.require_complete:
        print("INFO: no planar Reidemeister certificate is asserted")
    else:
        print("PASS: transcription fields are populated (geometric correctness still needs independent review)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
