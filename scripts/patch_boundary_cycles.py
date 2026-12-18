"""Combinatorial boundary cycles of selected crossing submaps.

The boundary is computed from the induced ribbon submap: selected crossing
rotations, internal edge pairings, and truncated external edges represented
by degree-one boundary darts. This computes the boundary of a regular
neighborhood in the encoded orientable ribbon surface; it does not by itself
prove that the neighborhood embeds as a disk in the plane.
"""
from __future__ import annotations

from dataclasses import dataclass

from scripts.verify_oriented_tangle_transcription import (
    OrientedTangle, validate_tangle,
)


@dataclass(frozen=True)
class PatchBoundaryReport:
    selected_crossing_ids: tuple[str, ...]
    boundary_cycles: tuple[tuple[str, ...], ...]
    attachment_halfedges: tuple[str, ...]
    attachment_orientations: tuple[tuple[str, str], ...]
    internal_arc_ids: tuple[str, ...]
    connected: bool
    components: int
    genus: int
    is_disk_neighborhood: bool


def patch_boundary_report(
    tangle: OrientedTangle, selected_crossing_ids: tuple[str, ...]
) -> PatchBoundaryReport:
    """Compute oriented-ribbon boundary cycles for a selected crossing set.

    Each boundary cycle is listed as the ordered sequence of selected
    halfedges whose incident arcs leave the selected submap. Arc direction
    is retained in the input tangle, while the ribbon boundary itself is
    unoriented and follows the supplied positive local rotations.
    """
    errors = validate_tangle(tangle)
    if errors:
        raise ValueError("invalid tangle: " + "; ".join(errors))
    if not selected_crossing_ids:
        raise ValueError("selected crossing IDs must be nonempty")
    if len(set(selected_crossing_ids)) != len(selected_crossing_ids):
        raise ValueError("selected crossing IDs must be distinct")

    crossing_by_id = {c.crossing_id: c for c in tangle.crossings}
    unknown = set(selected_crossing_ids) - set(crossing_by_id)
    if unknown:
        raise ValueError("unknown selected crossings: " + ", ".join(sorted(unknown)))
    selected = set(selected_crossing_ids)
    selected_halfedges = {
        h for cid in selected for h in crossing_by_id[cid].cyclic_order
    }

    def inside(endpoint):
        return endpoint[0] == "crossing" and endpoint[1] in selected_halfedges

    # Darts are tagged pairs. Boundary darts are formal leaves attached to
    # the selected halfedge whose arc exits the selected submap.
    alpha = {}
    sigma = {}
    attachment_direction = {}
    internal_arc_ids = []
    attachments = []
    adjacency = {cid: set() for cid in selected}

    for cid in selected:
        order = crossing_by_id[cid].cyclic_order
        for i, halfedge in enumerate(order):
            sigma[("h", halfedge)] = ("h", order[(i + 1) % 4])

    for arc in tangle.arcs:
        source_inside, target_inside = inside(arc.source), inside(arc.target)
        if source_inside and target_inside:
            left, right = ("h", arc.source[1]), ("h", arc.target[1])
            alpha[left], alpha[right] = right, left
            internal_arc_ids.append(arc.arc_id)
            left_crossing = next(c.crossing_id for c in tangle.crossings if arc.source[1] in c.cyclic_order)
            right_crossing = next(c.crossing_id for c in tangle.crossings if arc.target[1] in c.cyclic_order)
            adjacency[left_crossing].add(right_crossing)
            adjacency[right_crossing].add(left_crossing)
        elif source_inside or target_inside:
            endpoint = arc.source if source_inside else arc.target
            halfedge = endpoint[1]
            boundary_dart = ("b", halfedge)
            halfedge_dart = ("h", halfedge)
            alpha[halfedge_dart] = boundary_dart
            alpha[boundary_dart] = halfedge_dart
            sigma[boundary_dart] = boundary_dart
            attachments.append(halfedge)
            attachment_direction[halfedge] = "outward" if source_inside else "inward"

    # Connected components of the selected crossing graph.
    unseen_crossings = set(selected)
    component_count = 0
    while unseen_crossings:
        component_count += 1
        root = unseen_crossings.pop()
        stack = [root]
        while stack:
            current = stack.pop()
            for neighbor in adjacency[current]:
                if neighbor in unseen_crossings:
                    unseen_crossings.remove(neighbor)
                    stack.append(neighbor)

    phi = {dart: sigma[alpha[dart]] for dart in alpha}
    unseen_darts = set(phi)
    cycles = []
    while unseen_darts:
        start = min(unseen_darts)
        current = start
        cycle = []
        while current in unseen_darts:
            unseen_darts.remove(current)
            if current[0] == "b":
                cycle.append(current[1])
            current = phi[current]
        if current != start:
            raise ValueError("patch ribbon permutations do not decompose into disjoint cycles")
        # Keep boundary components with no external attachments: a closed
        # selected component still contributes a ribbon boundary cycle.
        cycles.append(tuple(cycle))

    # Deterministic cycle ordering without changing the cyclic order within
    # any component: rotate each cycle to its lexicographically least label.
    normalized_cycles = []
    for cycle in cycles:
        if not cycle:
            normalized_cycles.append(())
        else:
            rotations = tuple(cycle[i:] + cycle[:i] for i in range(len(cycle)))
            normalized_cycles.append(min(rotations))
    boundary_cycles = tuple(sorted(normalized_cycles))

    vertices = len(selected)
    edges = len(internal_arc_ids)
    euler_characteristic = vertices - edges
    numerator = 2 * component_count - len(boundary_cycles) - euler_characteristic
    if numerator < 0 or numerator % 2:
        raise ValueError("selected rotation submap has invalid orientable ribbon genus")
    genus = numerator // 2
    connected = component_count == 1
    is_disk = connected and genus == 0 and len(boundary_cycles) == 1

    return PatchBoundaryReport(
        tuple(selected_crossing_ids),
        boundary_cycles,
        tuple(h for c in tangle.crossings if c.crossing_id in selected for h in c.cyclic_order if h in set(attachments)),
        tuple((h, attachment_direction[h]) for c in tangle.crossings if c.crossing_id in selected for h in c.cyclic_order if h in set(attachments)),
        tuple(internal_arc_ids),
        connected,
        component_count,
        genus,
        is_disk,
    )

def patch_boundary_report_from_patch(crossings, internal_arcs) -> PatchBoundaryReport:
    """Compute the ribbon boundary of a replacement patch in isolation.

    Every halfedge not paired by an internal arc is treated as a boundary
    attachment. Unlike patch_boundary_report this routine needs no ambient
    four-port tangle, so it works for any finite number of attachments.
    Arc orientations are intentionally not inferred here.
    """
    crossings = tuple(crossings)
    internal_arcs = tuple(internal_arcs)
    if not crossings:
        raise ValueError("replacement patch must contain at least one crossing")

    crossing_ids = tuple(c.crossing_id for c in crossings)
    if any(not cid for cid in crossing_ids) or len(set(crossing_ids)) != len(crossing_ids):
        raise ValueError("replacement crossing IDs must be nonempty and unique")

    crossing_for_halfedge = {}
    sigma = {}
    for crossing in crossings:
        order = crossing.cyclic_order
        if len(order) != 4 or len(set(order)) != 4:
            raise ValueError(f"{crossing.crossing_id}: cyclic order must contain four distinct halfedges")
        if len(crossing.over_pair) != 2 or not set(crossing.over_pair).issubset(set(order)):
            raise ValueError(f"{crossing.crossing_id}: invalid overpair")
        positions = {h: i for i, h in enumerate(order)}
        i, j = (positions[h] for h in crossing.over_pair)
        if (i - j) % 4 != 2:
            raise ValueError(f"{crossing.crossing_id}: overpair must be opposite")
        if crossing.sign not in (-1, 1):
            raise ValueError(f"{crossing.crossing_id}: crossing sign must be +1 or -1")
        for h in order:
            if h in crossing_for_halfedge:
                raise ValueError(f"replacement halfedge label {h} is not globally unique")
            crossing_for_halfedge[h] = crossing.crossing_id
        for index, halfedge in enumerate(order):
            sigma[("h", halfedge)] = ("h", order[(index + 1) % 4])

    used = set()
    alpha = {}
    adjacency = {cid: set() for cid in crossing_ids}
    arc_ids = set()
    for arc in internal_arcs:
        if not arc.arc_id or arc.arc_id in arc_ids:
            raise ValueError("replacement internal arc IDs must be nonempty and unique")
        arc_ids.add(arc.arc_id)
        if arc.source == arc.target:
            raise ValueError(f"{arc.arc_id}: source and target must differ")
        endpoints = (arc.source, arc.target)
        if any(kind != "crossing" or label not in crossing_for_halfedge for kind, label in endpoints):
            raise ValueError(f"{arc.arc_id}: internal arc endpoints must be replacement crossing halfedges")
        labels = (arc.source[1], arc.target[1])
        if any(label in used for label in labels):
            raise ValueError("replacement halfedge is used by more than one internal arc")
        used.update(labels)
        left, right = (("h", label) for label in labels)
        alpha[left], alpha[right] = right, left
        left_id, right_id = (crossing_for_halfedge[label] for label in labels)
        adjacency[left_id].add(right_id)
        adjacency[right_id].add(left_id)

    attachments = set(crossing_for_halfedge) - used
    for halfedge in attachments:
        boundary_dart = ("b", halfedge)
        halfedge_dart = ("h", halfedge)
        alpha[halfedge_dart] = boundary_dart
        alpha[boundary_dart] = halfedge_dart
        sigma[boundary_dart] = boundary_dart

    unseen_crossings = set(crossing_ids)
    components = 0
    while unseen_crossings:
        components += 1
        root = unseen_crossings.pop()
        stack = [root]
        while stack:
            current = stack.pop()
            for neighbor in adjacency[current]:
                if neighbor in unseen_crossings:
                    unseen_crossings.remove(neighbor)
                    stack.append(neighbor)

    phi = {dart: sigma[alpha[dart]] for dart in alpha}
    unseen_darts = set(phi)
    cycles = []
    while unseen_darts:
        start = min(unseen_darts)
        current = start
        cycle = []
        while current in unseen_darts:
            unseen_darts.remove(current)
            if current[0] == "b":
                cycle.append(current[1])
            current = phi[current]
        if current != start:
            raise ValueError("replacement ribbon permutations do not decompose into disjoint cycles")
        cycles.append(tuple(cycle))

    normalized = []
    for cycle in cycles:
        if not cycle:
            normalized.append(())
        else:
            normalized.append(min(cycle[i:] + cycle[:i] for i in range(len(cycle))))
    boundary_cycles = tuple(sorted(normalized))

    vertices = len(crossings)
    edges = len(internal_arcs)
    euler_characteristic = vertices - edges
    numerator = 2 * components - len(boundary_cycles) - euler_characteristic
    if numerator < 0 or numerator % 2:
        raise ValueError("replacement rotation submap has invalid orientable ribbon genus")
    genus = numerator // 2
    connected = components == 1
    return PatchBoundaryReport(
        crossing_ids,
        boundary_cycles,
        tuple(h for crossing in crossings for h in crossing.cyclic_order if h in attachments),
        (),
        tuple(arc.arc_id for arc in internal_arcs),
        connected,
        components,
        genus,
        connected and genus == 0 and len(boundary_cycles) == 1,
    )
