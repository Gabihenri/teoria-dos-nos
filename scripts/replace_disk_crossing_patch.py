"""Disk-restricted replacement driven by the computed ribbon boundary."""
from __future__ import annotations

from scripts.patch_boundary_cycles import patch_boundary_report
from scripts.replace_crossing_patch import (
    CrossingPatchReplacement, PatchReplacementResult, replace_crossing_patch,
)
from scripts.verify_oriented_tangle_transcription import (
    Crossing, OrientedArc, OrientedTangle,
)


def replace_disk_crossing_patch(
    tangle: OrientedTangle,
    selected_crossing_ids: tuple[str, ...],
    replacement_crossings: tuple[Crossing, ...],
    replacement_internal_arcs: tuple[OrientedArc, ...],
    replacement_boundary_halfedges: tuple[str, ...],
) -> PatchReplacementResult:
    """Replace a connected genus-zero patch with exactly one ribbon boundary.

    The old attachment order is not supplied by the caller: it is extracted
    from the unique computed ribbon boundary cycle. The caller supplies the
    corresponding cyclic word on the replacement patch. This is a
    combinatorial disk-neighborhood splice, not a planar-isotopy certificate.
    """
    try:
        report = patch_boundary_report(tangle, selected_crossing_ids)
    except (TypeError, ValueError) as exc:
        return PatchReplacementResult(None, (f"cannot compute patch boundary: {exc}",), False, False)

    if not report.is_disk_neighborhood:
        return PatchReplacementResult(
            None,
            (
                "selected patch is not a connected genus-zero ribbon disk "
                f"with one boundary cycle (components={report.components}, "
                f"genus={report.genus}, boundary_cycles={len(report.boundary_cycles)})",
            ),
            False,
            False,
        )

    old_boundary_word = report.boundary_cycles[0]
    if len(old_boundary_word) != len(replacement_boundary_halfedges):
        return PatchReplacementResult(
            None,
            ("replacement boundary word must have the same number of attachments",),
            False,
            False,
        )
    if len(set(replacement_boundary_halfedges)) != len(replacement_boundary_halfedges):
        return PatchReplacementResult(
            None, ("replacement boundary halfedges must be distinct",), False, False
        )

    replacement = CrossingPatchReplacement(
        selected_crossing_ids=selected_crossing_ids,
        replacement_crossings=replacement_crossings,
        replacement_internal_arcs=replacement_internal_arcs,
        attachment_map=tuple(zip(old_boundary_word, replacement_boundary_halfedges)),
    )
    return replace_crossing_patch(
        tangle, replacement, computed_interface_order=old_boundary_word
    )
