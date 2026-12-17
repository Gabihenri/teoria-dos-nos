#!/usr/bin/env python3
"""Validate bookkeeping/readiness for the G2, L=3 tangle transcription.

This checks the source-level stage/move ledger and completeness of fields.
It does NOT prove planar isotopy or validate Reidemeister moves.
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


def _crossing_fields_complete(crossing: object) -> bool:
    if not isinstance(crossing, dict):
        return False
    cyclic = crossing.get("cyclic_half_edges")
    oriented = crossing.get("oriented_half_edges")
    return (
        isinstance(crossing.get("id"), str)
        and crossing["id"].strip() not in ("", "UNASSIGNED")
        and crossing.get("sign") in ("+", "-")
        and isinstance(cyclic, list) and len(cyclic) == 4
        and all(isinstance(edge, str) and edge.strip() for edge in cyclic)
        and len(set(cyclic)) == 4
        and isinstance(crossing.get("over_strand"), str)
        and crossing["over_strand"].strip() not in ("", "UNASSIGNED")
        and isinstance(oriented, list) and len(oriented) == 4
        and all(isinstance(edge, str) and edge.strip() for edge in oriented)
        and len(set(oriented)) == 4
        and set(oriented) == set(cyclic)
        and isinstance(crossing.get("local_disk"), str)
        and crossing["local_disk"].strip() not in ("", "UNASSIGNED")
    )


def validate(data: dict, require_complete: bool = False) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["document root must be a JSON object"]

    stages = data.get("stages")
    if not isinstance(stages, list) or len(stages) != 4:
        return ["stages must contain exactly four entries"]
    if not all(isinstance(stage, dict) for stage in stages):
        return ["every stage must be a JSON object"]

    stage_ids = [stage.get("id") for stage in stages]
    if not all(isinstance(sid, str) and sid.strip() for sid in stage_ids):
        return ["every stage needs a non-empty string ID"]
    if len(set(stage_ids)) != len(stage_ids):
        errors.append("stage IDs must be unique")
    by_id = {stage["id"]: stage for stage in stages}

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
        elif sign is None:
            errors.append(f"{sid}: cannot validate without a valid S0")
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

    moves = data.get("move_certificates")
    if not isinstance(moves, list):
        errors.append("move_certificates must be a list")
        moves = []
    if not all(isinstance(move, dict) for move in moves):
        errors.append("every move certificate must be a JSON object")
        normalized = []
    else:
        normalized = [
            (m.get("id"), m.get("type"), m.get("multiplicity"), m.get("from"), m.get("to"))
            for m in moves
        ]
        if any(type(m.get("multiplicity")) is not int for m in moves):
            errors.append("move multiplicities must be integers; booleans are not accepted")
        if any(
            not all(isinstance(m.get(field), str) and m.get(field).strip()
                    for field in ("id", "type", "from", "to"))
            for m in moves
        ):
            errors.append("move id, type, from, and to fields must be non-empty strings")
    if normalized != EXPECTED_MOVES:
        errors.append("move ledger must be M1=2R3, M2=2R1, M3=1R2 with consecutive stages")

    crossings: list[object] = []
    crossing_structure_consistent = True
    for stage in stages:
        stage_crossings = stage.get("crossings", [])
        if not isinstance(stage_crossings, list):
            errors.append(f"{stage.get('id')}: crossings must be a list")
            crossing_structure_consistent = False
            continue
        crossings.extend(stage_crossings)
        stage_ids = [
            c.get("id") for c in stage_crossings
            if isinstance(c, dict) and c.get("id") not in (None, "", "UNASSIGNED")
        ]
        if not all(isinstance(cid, str) and cid.strip() for cid in stage_ids):
            crossing_structure_consistent = False
        elif len(stage_ids) != len(set(stage_ids)):
            crossing_structure_consistent = False

        stage_half_edges = [
            edge
            for c in stage_crossings if isinstance(c, dict)
            for field in ("cyclic_half_edges", "oriented_half_edges")
            for edge in (c.get(field) if isinstance(c.get(field), list) else [])
            if isinstance(edge, str) and edge.strip()
        ]
        stage_records_well_formed = all(
            isinstance(c, dict)
            and isinstance(c.get("cyclic_half_edges"), list)
            and isinstance(c.get("oriented_half_edges"), list)
            and all(isinstance(edge, str) and edge.strip()
                    for edge in c["cyclic_half_edges"])
            and all(isinstance(edge, str) and edge.strip()
                    for edge in c["oriented_half_edges"])
            for c in stage_crossings
        )
        if not stage_records_well_formed:
            crossing_structure_consistent = False
        else:
            if len(stage_half_edges) != 2 * len(set(stage_half_edges)):
                crossing_structure_consistent = False
            if not all(
                set(c["cyclic_half_edges"]) == set(c["oriented_half_edges"])
                for c in stage_crossings
            ):
                crossing_structure_consistent = False

    complete = (
        bool(crossings)
        and all(_crossing_fields_complete(c) for c in crossings)
        and crossing_structure_consistent
    )

    moves_complete = bool(moves) and all(
        isinstance(m, dict)
        and m.get("verified") is True
        and isinstance(m.get("support_disks"), list)
        and len(m["support_disks"]) == m.get("multiplicity")
        and all(isinstance(disk, str) and disk.strip() for disk in m["support_disks"])
        and len(set(m["support_disks"])) == len(m["support_disks"])
        and m.get("boundary_fixed") is True
        for m in moves
    )
    if require_complete and not (complete and moves_complete):
        errors.append(
            "geometric certificate incomplete: crossing incidences and one support disk per move are required"
        )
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
    try:
        data = json.loads(Path(args.template).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read valid JSON input: {exc}")
        return 2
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
