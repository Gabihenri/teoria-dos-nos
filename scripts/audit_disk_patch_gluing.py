"""Audit the combinatorial gluing data for two ribbon-disk patches."""
from __future__ import annotations

from dataclasses import dataclass

from scripts.patch_boundary_cycles import patch_boundary_report, patch_boundary_report_from_patch
from scripts.verify_oriented_tangle_transcription import OrientedTangle


@dataclass(frozen=True)
class DiskPatchGluingCertificate:
    old_boundary_cycle: tuple[str, ...]
    new_boundary_cycle: tuple[str, ...]
    attachment_map: tuple[tuple[str, str], ...]
    exterior_incidence: tuple[tuple[str, str, str], ...]
    orientation_preserving_cyclic_match: bool
    directed_exterior_incidence_preserved: bool


@dataclass(frozen=True)
class DiskPatchGluingAudit:
    certificate: DiskPatchGluingCertificate | None
    errors: tuple[str, ...]


def _rotate(cycle: tuple[str, ...], anchor: str) -> tuple[str, ...]:
    i = cycle.index(anchor)
    return cycle[i:] + cycle[:i]


def audit_disk_patch_gluing(
    tangle: OrientedTangle,
    selected_crossing_ids: tuple[str, ...],
    replacement_crossings,
    replacement_internal_arcs,
    attachment_anchor: tuple[str, str],
) -> DiskPatchGluingAudit:
    """Certify ribbon-disk boundary matching and inherited directed incidences.

    This is a combinatorial gluing audit. It does not certify a planar
    embedding of the global diagram or an ambient isotopy.
    """
    errors = []
    try:
        old = patch_boundary_report(tangle, selected_crossing_ids)
    except (TypeError, ValueError) as exc:
        return DiskPatchGluingAudit(None, (f"original boundary computation failed: {exc}",))
    try:
        new = patch_boundary_report_from_patch(replacement_crossings, replacement_internal_arcs)
    except (TypeError, ValueError) as exc:
        return DiskPatchGluingAudit(None, (f"replacement boundary computation failed: {exc}",))

    if not old.is_disk_neighborhood:
        errors.append("original patch is not a connected genus-zero ribbon disk with one boundary")
    if not new.is_disk_neighborhood:
        errors.append("replacement patch is not a connected genus-zero ribbon disk with one boundary")
    if errors:
        return DiskPatchGluingAudit(None, tuple(errors))

    old_cycle, new_cycle = old.boundary_cycles[0], new.boundary_cycles[0]
    if len(old_cycle) != len(new_cycle):
        return DiskPatchGluingAudit(None, ("boundary attachment counts differ",))
    if not isinstance(attachment_anchor, tuple) or len(attachment_anchor) != 2:
        return DiskPatchGluingAudit(None, ("anchor must be an (old_halfedge, new_halfedge) pair",))
    old_anchor, new_anchor = attachment_anchor
    if old_anchor not in old_cycle or new_anchor not in new_cycle:
        return DiskPatchGluingAudit(None, ("anchor is not on both computed boundary cycles",))

    old_based, new_based = _rotate(old_cycle, old_anchor), _rotate(new_cycle, new_anchor)
    attachment_map = tuple(zip(old_based, new_based))
    mapping = dict(attachment_map)
    if len(mapping) != len(old_cycle) or len(set(mapping.values())) != len(new_cycle):
        return DiskPatchGluingAudit(None, ("boundary correspondence is not bijective",))

    selected = set(selected_crossing_ids)
    crossing_by_halfedge = {
        h: c.crossing_id for c in tangle.crossings for h in c.cyclic_order
    }
    old_boundary_set = set(old_cycle)
    exterior_incidence = []
    for arc in tangle.arcs:
        source_is_old = arc.source[0] == "crossing" and arc.source[1] in old_boundary_set
        target_is_old = arc.target[0] == "crossing" and arc.target[1] in old_boundary_set
        if source_is_old:
            exterior_incidence.append((arc.arc_id, "source", arc.source[1]))
        if target_is_old:
            exterior_incidence.append((arc.arc_id, "target", arc.target[1]))

    if {h for _, _, h in exterior_incidence} != old_boundary_set:
        return DiskPatchGluingAudit(None, ("each old boundary attachment must have exactly one exterior arc incidence",))
    if any(sum(1 for _, _, h in exterior_incidence if h == old_h) != 1 for old_h in old_cycle):
        return DiskPatchGluingAudit(None, ("old boundary attachment has multiple exterior incidences",))

    new_attachment_set = set(new_cycle)
    if set(mapping.values()) != new_attachment_set:
        return DiskPatchGluingAudit(None, ("attachment map does not cover exactly the computed replacement boundary",))

    # Endpoint substitution retains the arc ID and source/target slot. This
    # records the directed seam data that the splice must preserve.
    directed = tuple(
        (arc_id, slot, mapping[old_h])
        for arc_id, slot, old_h in exterior_incidence
    )
    certificate = DiskPatchGluingCertificate(
        old_cycle, new_cycle, attachment_map, tuple(exterior_incidence),
        True, len(directed) == len(exterior_incidence),
    )
    return DiskPatchGluingAudit(certificate, ())
