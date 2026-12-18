"""Necessary-condition filter for proposed Reidemeister moves.

This module deliberately does NOT certify local Reidemeister geometry. It
checks only diagram validity, fixed relative-boundary data, and the crossing
count change associated with the declared move type.
"""
from __future__ import annotations

from scripts.verify_oriented_tangle_transcription import (
    OrientedTangle,
    relative_boundary_errors,
    validate_tangle,
)


_CROSSING_DELTAS = {
    "R1": {1, -1},
    "R2": {2, -2},
    "R3": {0},
}


def reidemeister_candidate_errors(
    move_type: str, initial: OrientedTangle, final: OrientedTangle
) -> list[str]:
    """Check necessary conditions for a proposed relative-boundary move.

    An empty error list means only that the pair passes this coarse filter.
    It is NOT a certificate that the local patch is an R1, R2, or R3 move.
    A genuine certificate must additionally identify an embedded move disk,
    its boundary attachment data, and the before/after local tangle pattern.
    """
    if move_type not in _CROSSING_DELTAS:
        return [f"unsupported Reidemeister move type: {move_type}"]

    errors: list[str] = []
    for label, tangle in (("initial", initial), ("final", final)):
        validation = validate_tangle(tangle)
        if validation:
            errors.append(f"{label} tangle is invalid: " + "; ".join(validation))
    if errors:
        return errors

    errors.extend(relative_boundary_errors(initial, final))
    delta = len(final.crossings) - len(initial.crossings)
    if delta not in _CROSSING_DELTAS[move_type]:
        allowed = ", ".join(str(value) for value in sorted(_CROSSING_DELTAS[move_type]))
        errors.append(
            f"{move_type} crossing-count change must be one of {{{allowed}}}; got {delta}"
        )
    return errors
