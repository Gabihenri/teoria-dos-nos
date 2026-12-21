"""Global disk-planarity audit after a ribbon-disk patch replacement."""
from __future__ import annotations

from dataclasses import dataclass

from scripts.audit_disk_patch_gluing import audit_disk_patch_gluing
from scripts.replace_crossing_patch import CrossingPatchReplacement, replace_crossing_patch
from scripts.verify_oriented_tangle_transcription import Crossing, OrientedArc, OrientedTangle
from scripts.verify_tangle_disk_planarity import validate_disk_planarity


@dataclass(frozen=True)
class GlobalPatchPlanarityAudit:
    candidate_tangle: OrientedTangle | None
    attachment_map: tuple[tuple[str, str], ...]
    planarity_errors: tuple[str, ...]
    combinatorial_errors: tuple[str, ...]

    @property
    def is_globally_disk_planar(self) -> bool:
        return (
            self.candidate_tangle is not None
            and not self.combinatorial_errors
            and not self.planarity_errors
        )


def audit_global_disk_planarity_after_patch(
    tangle: OrientedTangle,
    selected_crossing_ids: tuple[str, ...],
    replacement_crossings: tuple[Crossing, ...],
    replacement_internal_arcs: tuple[OrientedArc, ...],
    attachment_anchor: tuple[str, str],
) -> GlobalPatchPlanarityAudit:
    """Build the splice and test its complete rotation system for disk planarity.

    The global test is performed on the post-splice tangle, not inferred from
    the two local patch genera. It certifies only the supplied rotation system.
    """
    gluing = audit_disk_patch_gluing(
        tangle, selected_crossing_ids, replacement_crossings,
        replacement_internal_arcs, attachment_anchor,
    )
    if gluing.certificate is None:
        return GlobalPatchPlanarityAudit(None, (), (), gluing.errors)

    cert = gluing.certificate
    replacement = CrossingPatchReplacement(
        selected_crossing_ids=selected_crossing_ids,
        replacement_crossings=tuple(replacement_crossings),
        replacement_internal_arcs=tuple(replacement_internal_arcs),
        attachment_map=cert.attachment_map,
    )
    splice = replace_crossing_patch(
        tangle, replacement, computed_interface_order=cert.old_boundary_cycle
    )
    if splice.tangle is None:
        return GlobalPatchPlanarityAudit(None, cert.attachment_map, (), splice.errors)

    errors = tuple(validate_disk_planarity(splice.tangle))
    return GlobalPatchPlanarityAudit(
        splice.tangle, cert.attachment_map, errors, ()
    )
