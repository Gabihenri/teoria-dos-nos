"""Combinatorial recognizer for the local R1 curl pattern.

This verifies a finite rotation-system pattern and oriented attachments. It
does not certify a planar embedding, a geometric disk, or an ambient isotopy.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class R1CurlPatch:
    cyclic_order: tuple[str, str, str, str]
    over_pair: tuple[str, str]
    loop_pair: tuple[str, str]
    incoming_attachment: str
    incoming_halfedge: str
    outgoing_attachment: str
    outgoing_halfedge: str
    crossing_sign: int


def r1_curl_patch_errors(patch: R1CurlPatch) -> list[str]:
    errors: list[str] = []
    order = patch.cyclic_order
    if len(order) != 4 or len(set(order)) != 4:
        return ["crossing rotation must contain four distinct halfedges"]

    if len(patch.over_pair) != 2 or len(set(patch.over_pair)) != 2:
        errors.append("over_pair must contain two distinct halfedges")
    elif not set(patch.over_pair).issubset(order):
        errors.append("over_pair must be contained in crossing rotation")
    else:
        positions = {h: i for i, h in enumerate(order)}
        i, j = (positions[h] for h in patch.over_pair)
        if (i - j) % 4 != 2:
            errors.append("over_pair must be opposite at the crossing")

    if len(patch.loop_pair) != 2 or len(set(patch.loop_pair)) != 2:
        errors.append("loop_pair must contain two distinct halfedges")
    elif not set(patch.loop_pair).issubset(order):
        errors.append("loop_pair must be contained in crossing rotation")
    else:
        positions = {h: i for i, h in enumerate(order)}
        i, j = (positions[h] for h in patch.loop_pair)
        if (i - j) % 4 not in (1, 3):
            errors.append("R1 loop must join adjacent halfedges")

    if patch.incoming_attachment == patch.outgoing_attachment:
        errors.append("R1 patch attachments must be distinct")
    if not patch.incoming_attachment or not patch.outgoing_attachment:
        errors.append("both oriented exterior attachments must be named")
    remaining = set(order) - set(patch.loop_pair)
    exterior_halfedges = {patch.incoming_halfedge, patch.outgoing_halfedge}
    if len(exterior_halfedges) != 2:
        errors.append("incoming and outgoing exterior halfedges must be distinct")
    elif exterior_halfedges != remaining:
        errors.append("exterior halfedges must be exactly the two non-loop halfedges")
    if patch.crossing_sign not in (-1, 1):
        errors.append("crossing sign must be +1 or -1")
    return errors
