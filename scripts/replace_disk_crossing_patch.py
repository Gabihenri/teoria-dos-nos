
"""Disk-restricted replacement using independently computed ribbon boundaries."""
from __future__ import annotations

from scripts.patch_boundary_cycles import patch_boundary_report, patch_boundary_report_from_patch
from scripts.audit_disk_patch_gluing import audit_disk_patch_gluing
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
    audit = audit_disk_patch_gluing(
        tangle, selected_crossing_ids, replacement_crossings,
        replacement_internal_arcs, attachment_anchor,
    )
    if audit.certificate is None:
        return PatchReplacementResult(None, audit.errors, False, False)

    certificate = audit.certificate
    old_cycle = certificate.old_boundary_cycle
    attachment_map = certificate.attachment_map

    replacement = CrossingPatchReplacement(
        selected_crossing_ids=selected_crossing_ids,
        replacement_crossings=tuple(replacement_crossings),
        replacement_internal_arcs=tuple(replacement_internal_arcs),
        attachment_map=attachment_map,
    )
    return replace_crossing_patch(tangle, replacement, computed_interface_order=old_cycle)
