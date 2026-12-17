#!/usr/bin/env python3
"""Validate crossing identity lineage across the four G2, L=3 diagrams.

This is a bookkeeping verifier only. It does not infer identities from the
published raster figure and does not certify Reidemeister isotopy.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

EXPECTED_STAGE_COUNTS = {"S0": 3, "S1": 3, "S2": 1, "S3": 3}

EXPECTED = [
    ("M1", "R3", "S0", "S1", 2),
    ("M2", "R1", "S1", "S2", 2),
    ("M3", "R2", "S2", "S3", 1),
]


def validate(data: object) -> list[str]:
    if not isinstance(data, dict):
        return ["document root must be an object"]
    stages = data.get("stages")
    if not isinstance(stages, list) or not all(isinstance(s, dict) for s in stages):
        return ["stages must be a list of objects"]
    raw_stage_ids = [s.get("id") for s in stages]
    if not all(isinstance(sid, str) and sid.strip() for sid in raw_stage_ids):
        return ["every stage needs a non-empty string ID"]
    if len(set(raw_stage_ids)) != len(raw_stage_ids):
        return ["stage IDs must be unique"]
    stage_map = {s["id"]: s for s in stages}
    if set(stage_map) != set(EXPECTED_STAGE_COUNTS):
        return ["stages must be exactly S0, S1, S2, and S3"]
    ids_by_stage: dict[str, set[str]] = {}
    errors: list[str] = []
    for sid, stage in stage_map.items():
        crossings = stage.get("crossings")
        if not isinstance(sid, str) or not isinstance(crossings, list):
            errors.append(f"{sid}: crossings must be a list")
            continue
        ids = [c.get("id") for c in crossings if isinstance(c, dict)]
        if len(ids) != len(crossings) or not all(
            isinstance(cid, str) and cid.strip() and cid != "UNASSIGNED" for cid in ids
        ):
            errors.append(f"{sid}: every crossing needs an assigned string ID")
            continue
        if len(ids) != len(set(ids)):
            errors.append(f"{sid}: crossing IDs must be unique within the stage")
        if len(ids) != EXPECTED_STAGE_COUNTS[sid]:
            errors.append(
                f"{sid}: expected {EXPECTED_STAGE_COUNTS[sid]} crossings from the L=3 move ledger"
            )
        ids_by_stage[sid] = set(ids)

    transitions = data.get("crossing_lineage")
    if not isinstance(transitions, list) or len(transitions) != len(EXPECTED):
        return errors + ["crossing_lineage must contain exactly three transitions"]

    for index, (mid, kind, source, target, multiplicity) in enumerate(EXPECTED):
        item = transitions[index]
        if not isinstance(item, dict):
            errors.append(f"{mid}: transition must be an object")
            continue
        if (item.get("move_id"), item.get("type"), item.get("from"), item.get("to")) != (
            mid, kind, source, target
        ):
            errors.append(f"{mid}: transition metadata does not match the source move ledger")
            continue
        fields = ("persistent", "removed", "introduced")
        if not all(isinstance(item.get(field), list) for field in fields):
            errors.append(f"{mid}: persistent/removed/introduced must be lists")
            continue
        values = {field: item[field] for field in fields}
        if not all(
            all(isinstance(value, str) and value.strip() for value in values[field])
            for field in fields
        ):
            errors.append(f"{mid}: lineage IDs must be non-empty strings")
            continue
        if any(len(values[field]) != len(set(values[field])) for field in fields):
            errors.append(f"{mid}: duplicate ID within a lineage category")
            continue
        categories = [set(values[field]) for field in fields]
        if (categories[0] & categories[1]) or (categories[0] & categories[2]) or (categories[1] & categories[2]):
            errors.append(f"{mid}: lineage categories must be pairwise disjoint")
            continue
        if source not in ids_by_stage or target not in ids_by_stage:
            errors.append(f"{mid}: source or target stage has invalid crossing records")
            continue
        if categories[0] | categories[1] != ids_by_stage[source]:
            errors.append(f"{mid}: persistent plus removed IDs must equal source crossings")
        if categories[0] | categories[2] != ids_by_stage[target]:
            errors.append(f"{mid}: persistent plus introduced IDs must equal target crossings")
        if kind == "R3" and (categories[1] or categories[2]):
            errors.append(f"{mid}: R3 must preserve crossing identities")
        if kind == "R1" and (len(categories[1]) != multiplicity or categories[2]):
            errors.append(f"{mid}: expected {multiplicity} removed and no introduced crossings")
        if kind == "R2" and (categories[1] or len(categories[2]) != 2 * multiplicity):
            errors.append(f"{mid}: expected {2 * multiplicity} introduced and no removed crossings")
    # A removed crossing identity cannot be resurrected by a later move.
    # An introduced identity must be new relative to every earlier stage.
    for index, item in enumerate(transitions):
        if not isinstance(item, dict):
            continue
        source = EXPECTED[index][2]
        target = EXPECTED[index][3]
        introduced = item.get("introduced")
        removed = item.get("removed")
        if not isinstance(introduced, list) or not isinstance(removed, list):
            continue
        prior_ids = set().union(
            *(ids_by_stage.get(sid, set()) for sid in ("S0", "S1", "S2")[:index + 1])
        )
        if any(cid in prior_ids for cid in introduced if isinstance(cid, str)):
            errors.append(f"{EXPECTED[index][0]}: introduced IDs must be new, not reused")
        future_ids = set().union(
            *(ids_by_stage.get(sid, set()) for sid in ("S1", "S2", "S3")[index + 1:])
        )
        if any(cid in future_ids for cid in removed if isinstance(cid, str)):
            errors.append(f"{EXPECTED[index][0]}: removed IDs cannot reappear in later stages")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", default="data/g2_L3_tangle_transcription.template.json")
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read JSON: {exc}")
        return 2
    errors = validate(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("PASS: crossing identity lineage is internally consistent")
    print("INFO: bookkeeping only; no geometric Reidemeister certificate is asserted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
