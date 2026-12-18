"""Safe combinatorial replacement of a selected crossing patch.

This is a data-level splice. It preserves every exterior arc and its
orientation by endpoint substitution, but does not infer a planar patch
boundary or certify that the replacement is a geometric Reidemeister move.
"""
from __future__ import annotations

from dataclasses import dataclass

from scripts.verify_oriented_tangle_transcription import (
    Crossing, OrientedArc, OrientedTangle, validate_tangle,
)


@dataclass(frozen=True)
class CrossingPatchReplacement:
    selected_crossing_ids: tuple[str, ...]
    replacement_crossings: tuple[Crossing, ...]
    replacement_internal_arcs: tuple[OrientedArc, ...]
    # Ordered pairs old halfedge label -> new halfedge label.
    # Pair order is the declared interface word and must follow the old
    # crossing/rotation traversal used by this finite data model.
    attachment_map: tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class PatchReplacementResult:
    tangle: OrientedTangle | None
    errors: tuple[str, ...]
    preserved_exterior_arcs: bool
    preserved_boundary_order: bool


def replace_crossing_patch(
    tangle: OrientedTangle,
    replacement: CrossingPatchReplacement,
    computed_interface_order: tuple[str, ...] | None = None,
) -> PatchReplacementResult:
    """Replace selected crossing vertices while retaining the exterior graph.

    Arcs with both endpoints in the selected patch are removed and replaced
    by replacement_internal_arcs. Arcs with exactly one selected endpoint
    retain their arc ID, other endpoint, and source/target orientation; only
    the selected halfedge label is substituted using attachment_map.
    """
    errors: list[str] = []
    initial_errors = validate_tangle(tangle)
    if initial_errors:
        return PatchReplacementResult(
            None, ("input tangle is invalid: " + "; ".join(initial_errors),),
            False, False,
        )

    selected = replacement.selected_crossing_ids
    if not selected or len(set(selected)) != len(selected):
        errors.append("selected crossing IDs must be nonempty and distinct")
    crossing_by_id = {c.crossing_id: c for c in tangle.crossings}
    unknown = [cid for cid in selected if cid not in crossing_by_id]
    if unknown:
        errors.append("unknown selected crossing IDs: " + ", ".join(unknown))
    if errors:
        return PatchReplacementResult(None, tuple(errors), False, False)

    selected_set = set(selected)
    # A halfedge is an interface attachment iff its unique incident arc
    # has its other endpoint outside the selected crossing set.
    def endpoint_selected(endpoint):
        return endpoint[0] == "crossing" and endpoint[1] in {
            h for cid in selected_set for h in crossing_by_id[cid].cyclic_order
        }

    interface_halfedges = set()
    internal_arc_ids = set()
    exterior_arcs = []
    for arc in tangle.arcs:
        source_in, target_in = endpoint_selected(arc.source), endpoint_selected(arc.target)
        if source_in and target_in:
            internal_arc_ids.add(arc.arc_id)
        elif source_in or target_in:
            inside = arc.source if source_in else arc.target
            interface_halfedges.add(inside[1])
            exterior_arcs.append(arc)
        else:
            exterior_arcs.append(arc)
    old_interface = tuple(
        halfedge
        for crossing in tangle.crossings if crossing.crossing_id in selected_set
        for halfedge in crossing.cyclic_order
        if halfedge in interface_halfedges
    )

    attachment_map = replacement.attachment_map
    old_keys = tuple(old for old, _ in attachment_map)
    new_values = tuple(new for _, new in attachment_map)
    if computed_interface_order is None:
        if old_keys != tuple(old_interface):
            errors.append("attachment map keys must match the ordered patch interface exactly")
    else:
        if (
            len(computed_interface_order) != len(old_interface)
            or set(computed_interface_order) != set(old_interface)
            or old_keys != computed_interface_order
        ):
            errors.append("computed interface word must be an exact ordering of the patch attachments")
    if len(set(old_keys)) != len(old_keys):
        errors.append("attachment map contains repeated old halfedges")
    if len(set(new_values)) != len(new_values):
        errors.append("attachment map must be one-to-one")
    if len(replacement.replacement_crossings) == 0:
        errors.append("replacement patch must contain at least one crossing")
    new_crossing_ids = [c.crossing_id for c in replacement.replacement_crossings]
    if len(set(new_crossing_ids)) != len(new_crossing_ids):
        errors.append("replacement crossing IDs must be distinct")
    if selected_set.intersection(new_crossing_ids):
        errors.append("replacement crossing IDs must not reuse selected IDs")
    retained_ids = set(crossing_by_id) - selected_set
    if retained_ids.intersection(new_crossing_ids):
        errors.append("replacement crossing IDs collide with retained crossings")

    new_halfedges = {
        h for crossing in replacement.replacement_crossings
        for h in crossing.cyclic_order
    }
    if len(new_halfedges) != 4 * len(replacement.replacement_crossings):
        errors.append("replacement halfedge labels must be globally unique")
    retained_halfedges = {
        h for crossing in tangle.crossings if crossing.crossing_id not in selected_set
        for h in crossing.cyclic_order
    }
    if retained_halfedges.intersection(new_halfedges):
        errors.append("replacement halfedge labels collide with retained halfedges")
    if set(new_values) - new_halfedges:
        errors.append("attachment map targets must belong to replacement crossings")

    internal_new_ids = [arc.arc_id for arc in replacement.replacement_internal_arcs]
    retained_arc_ids = {arc.arc_id for arc in tangle.arcs if arc.arc_id not in internal_arc_ids}
    if len(set(internal_new_ids)) != len(internal_new_ids):
        errors.append("replacement internal arc IDs must be distinct")
    if retained_arc_ids.intersection(internal_new_ids):
        errors.append("replacement internal arc IDs collide with retained arc IDs")
    for arc in replacement.replacement_internal_arcs:
        if not endpoint_selected_new(arc.source, new_halfedges) or not endpoint_selected_new(
            arc.target, new_halfedges
        ):
            errors.append(f"{arc.arc_id}: replacement internal arcs must stay inside the replacement patch")

    if errors:
        return PatchReplacementResult(None, tuple(errors), False, False)

    mapping = dict(attachment_map)
    def substitute(endpoint):
        if endpoint[0] == "crossing" and endpoint[1] in mapping:
            return ("crossing", mapping[endpoint[1]])
        return endpoint

    retained_crossings = tuple(
        c for c in tangle.crossings if c.crossing_id not in selected_set
    )
    candidate_arcs = []
    for arc in exterior_arcs:
        candidate_arcs.append(OrientedArc(
            arc.arc_id, substitute(arc.source), substitute(arc.target)
        ))
    candidate_arcs.extend(replacement.replacement_internal_arcs)
    candidate = OrientedTangle(
        tangle.tangle_id + "-patch-replaced",
        tangle.boundary_order,
        retained_crossings + replacement.replacement_crossings,
        tuple(candidate_arcs),
    )
    final_errors = validate_tangle(candidate)
    if final_errors:
        return PatchReplacementResult(
            None, ("replacement creates invalid global tangle: " + "; ".join(final_errors),),
            False, candidate.boundary_order == tangle.boundary_order,
        )

    # Compare exterior arcs structurally after reversing the endpoint map.
    # The unchanged endpoint and directed source/target position must match.
    exterior_preserved = True
    for old_arc in exterior_arcs:
        new_arc = next((a for a in candidate.arcs if a.arc_id == old_arc.arc_id), None)
        if new_arc is None or new_arc.source != substitute(old_arc.source) or new_arc.target != substitute(old_arc.target):
            exterior_preserved = False
            break
    return PatchReplacementResult(
        candidate, (), exterior_preserved,
        candidate.boundary_order == tangle.boundary_order,
    )


def endpoint_selected_new(endpoint, halfedge_labels):
    return endpoint[0] == "crossing" and endpoint[1] in halfedge_labels
