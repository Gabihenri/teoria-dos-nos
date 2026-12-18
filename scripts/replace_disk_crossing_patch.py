
"""Disk-restricted replacement using independently computed ribbon boundaries."""
from __future__ import annotations

from scripts.patch_boundary_cycles import patch_boundary_report, patch_boundary_report_from_patch
from scripts.replace_crossing_patch import CrossingPatchReplacement, PatchReplacementResult, replace_crossing_patch
from scripts.verify_oriented_tangle_transcription import Crossing, OrientedArc, OrientedTangle


def _rotate_to(cycle: tuple[str, ...], anchor: str) -> tuple[str, ...]:
    index = cycle.index(anchor)
    return cycle[index:] + cycle[:index]


def replace_disk_crossing_patch(
    tangle: OrientedTangle,
    selected_crossing_ids: tuple[str, ...],
    replacement_crossings: tuple[Crossing, ...],
    replacement_internal_arcs: tuple[OrientedArc, ...],
    attachment_anchor: tuple[str, str],
) -> PatchReplacementResult:
    """Replace one ribbon disk by another, computing both boundary cycles.

    attachment_anchor is one correspondence (old halfedge, new halfedge).
    It fixes the unavoidable cyclic phase ambiguity: two unbased cyclic words
    determine a cyclic order, but not a unique pointwise attachment bijection.
    Remaining attachments are paired in orientation-preserving cyclic order.
    """
    try:
        old_report = patch_boundary_report(tangle, selected_crossing_ids)
    except (TypeError, ValueError) as exc:
        return PatchReplacementResult(None, (f"cannot compute original patch boundary: {exc}",), False, False)

    if not old_report.is_disk_neighborhood:
        return PatchReplacementResult(
            None,
            ("original patch is not a connected genus-zero ribbon disk "
             f"with one boundary cycle (components={old_report.components}, "
             f"genus={old_report.genus}, boundary_cycles={len(old_report.boundary_cycles)})",),
            False, False,
        )

    try:
        new_report = patch_boundary_report_from_patch(replacement_crossings, replacement_internal_arcs)
    except (TypeError, ValueError) as exc:
        return PatchReplacementResult(None, (f"cannot compute replacement patch boundary: {exc}",), False, False)

    if not new_report.is_disk_neighborhood:
        return PatchReplacementResult(
            None,
            ("replacement patch is not a connected genus-zero ribbon disk "
             f"with one boundary cycle (components={new_report.components}, "
             f"genus={new_report.genus}, boundary_cycles={len(new_report.boundary_cycles)})",),
            False, False,
        )

    old_cycle = old_report.boundary_cycles[0]
    new_cycle = new_report.boundary_cycles[0]
    if len(old_cycle) != len(new_cycle):
        return PatchReplacementResult(
            None, ("original and replacement disk boundaries have different attachment counts",),
            False, False,
        )

    if not isinstance(attachment_anchor, tuple) or len(attachment_anchor) != 2:
        return PatchReplacementResult(None, ("attachment_anchor must be (old_halfedge, new_halfedge)",), False, False)
    old_anchor, new_anchor = attachment_anchor
    if old_anchor not in old_cycle or new_anchor not in new_cycle:
        return PatchReplacementResult(None, ("attachment anchor must identify one attachment on each computed boundary",), False, False)

    old_based = _rotate_to(old_cycle, old_anchor)
    new_based = _rotate_to(new_cycle, new_anchor)
    attachment_map = tuple(zip(old_based, new_based))
    replacement = CrossingPatchReplacement(
        selected_crossing_ids=selected_crossing_ids,
        replacement_crossings=tuple(replacement_crossings),
        replacement_internal_arcs=tuple(replacement_internal_arcs),
        attachment_map=attachment_map,
    )
    return replace_crossing_patch(tangle, replacement, computed_interface_order=old_cycle)
