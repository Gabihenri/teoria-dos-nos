#!/usr/bin/env python3
"""Fail-closed readiness gate for the paired G2 L=3 R3 transcription template.

This tool checks completeness and internal identity constraints only. It does
not certify a Reidemeister move, validate a planar embedding, or establish
that a transcription matches the source figure.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

REQUIRED_R3_FIELDS = (
    "ports",
    "cyclic_port_order",
    "strand_paths",
    "crossings",
    "over_under",
    "oriented_signs",
    "rotation_system",
)
REQUIRED_LOCAL_FIELDS = (
    "port_correspondence_before_after",
    "no_additional_arcs_or_crossings_in_disk",
)


def _missing(value: Any) -> bool:
    if value is None:
        return True
    if isinstance(value, str) and not value.strip():
        return True
    if isinstance(value, (list, dict)) and not value:
        return True
    return False


def validate_template(data: Any) -> list[str]:
    """Return blockers; an empty list means complete enough for human review only."""
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["root must be a JSON object"]

    case = data.get("case")
    if not isinstance(case, dict):
        return ["case must be an object"]
    if case.get("L") != 3:
        errors.append("case.L must equal 3")
    if case.get("sign_parameter") not in ("+", "-"):
        errors.append("case.sign_parameter must be '+' or '-'")

    shared = data.get("shared_structure")
    if not isinstance(shared, dict):
        errors.append("shared_structure must be an object")
        shared = {}
    if _missing(shared.get("seed_strand_id")):
        errors.append("shared seed_strand_id is required")
    if shared.get("extreme_crossings_distinct") is not True:
        errors.append("extreme_crossings_distinct must be explicitly true")
    z_left = shared.get("left_extreme_crossing_id")
    z_right = shared.get("right_extreme_crossing_id")
    if _missing(z_left) or _missing(z_right):
        errors.append("both extreme crossing IDs are required")
    elif z_left == z_right:
        errors.append("left and right extreme crossing IDs must be distinct")

    moves = data.get("local_moves")
    if not isinstance(moves, list) or len(moves) != 2:
        errors.append("exactly two local_moves (left and right) are required")
        moves = []

    observed_sides: set[str] = set()
    observed_disks: set[str] = set()
    observed_crossings: set[str] = set()
    for index, move in enumerate(moves):
        prefix = f"local_moves[{index}]"
        if not isinstance(move, dict):
            errors.append(f"{prefix} must be an object")
            continue
        side = move.get("side")
        if side not in ("left", "right") or side in observed_sides:
            errors.append(f"{prefix}.side must uniquely identify left/right")
        else:
            observed_sides.add(side)

        if move.get("seed_strand_id") != shared.get("seed_strand_id"):
            errors.append(f"{prefix} must use the shared seed strand")
        disk = move.get("disk_id")
        if _missing(disk) or disk in observed_disks:
            errors.append(f"{prefix}.disk_id must be present and unique")
        else:
            observed_disks.add(disk)

        expected_z = z_left if side == "left" else z_right if side == "right" else None
        if move.get("distinguished_extreme_crossing_id") != expected_z:
            errors.append(f"{prefix} must reference the corresponding extreme crossing")

        r3 = move.get("r3")
        if not isinstance(r3, dict):
            errors.append(f"{prefix}.r3 must be an object")
            continue
        for state_name in ("before", "after"):
            state = r3.get(state_name)
            if not isinstance(state, dict):
                errors.append(f"{prefix}.r3.{state_name} must be an object")
                continue
            for field in REQUIRED_R3_FIELDS:
                if _missing(state.get(field)):
                    errors.append(f"{prefix}.r3.{state_name}.{field} is missing")
        for field in REQUIRED_LOCAL_FIELDS:
            if _missing(r3.get(field)):
                errors.append(f"{prefix}.r3.{field} is missing")

        r1 = move.get("following_r1")
        if not isinstance(r1, dict) or r1.get("removed_crossing_id") != expected_z:
            errors.append(f"{prefix}.following_r1 must remove its distinguished extreme crossing")

    if observed_sides != {"left", "right"}:
        errors.append("both left and right local moves must be present")

    residual = data.get("residual_state")
    if not isinstance(residual, dict):
        errors.append("residual_state must be an object")
    else:
        if residual.get("crossing_count_after_two_r3_and_two_r1") != 1:
            errors.append("residual state must record one crossing after the two R3/R1 pairs")
        if _missing(residual.get("remaining_crossing_sign")):
            errors.append("remaining residual crossing sign is missing")
        r2 = residual.get("r2_insertion")
        if not isinstance(r2, dict):
            errors.append("residual R2 insertion record is missing")
        else:
            for field in ("disk_id", "inserted_pair_signs", "pair_is_cancelable"):
                if _missing(r2.get(field)):
                    errors.append(f"residual R2 field {field} is missing")
        if residual.get("final_crossing_count") != 3:
            errors.append("final crossing count must be 3 for L=3")
        for field in ("final_sign_sequence_in_source_order", "expected_sign_multiset"):
            if _missing(residual.get(field)):
                errors.append(f"residual field {field} is missing")

    audit = data.get("audit")
    if not isinstance(audit, dict):
        errors.append("audit block is required")
    else:
        if audit.get("independent_certificate") is True:
            errors.append("template gate cannot declare an independent certificate")
    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(f"usage: {Path(argv[0]).name} TEMPLATE.json", file=sys.stderr)
        return 2
    path = Path(argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"cannot read valid JSON: {exc}", file=sys.stderr)
        return 2
    errors = validate_template(data)
    if errors:
        print("BLOCKED: template is incomplete or internally inconsistent")
        for error in errors:
            print(f"- {error}")
        return 1
    print("READY_FOR_HUMAN_REVIEW_ONLY")
    print("This is not a geometric, topological, or source-transcription certificate.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
