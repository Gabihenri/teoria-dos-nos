#!/usr/bin/env python3
"""Validate combinatorial consistency of a supplied oriented tangle transcription.

This checks incidence/orientation bookkeeping only. It does NOT infer a planar
embedding, crossing signs, or Reidemeister moves from a source figure.
"""
from __future__ import annotations
from dataclasses import dataclass

Endpoint = tuple[str, str]  # ("crossing", "globally_unique_halfedge_id") or ("port", "port_id")

@dataclass(frozen=True)
class Crossing:
    crossing_id: str
    cyclic_order: tuple[str, str, str, str]
    over_pair: tuple[str, str]
    sign: int

@dataclass(frozen=True)
class OrientedArc:
    arc_id: str
    source: Endpoint
    target: Endpoint

@dataclass(frozen=True)
class OrientedTangle:
    tangle_id: str
    boundary_order: tuple[str, str, str, str]
    crossings: tuple[Crossing, ...]
    arcs: tuple[OrientedArc, ...]

def validate_tangle(tangle: OrientedTangle) -> list[str]:
    errors: list[str] = []
    if not tangle.tangle_id:
        errors.append("tangle id must be nonempty")
    if len(tangle.boundary_order) != 4 or len(set(tangle.boundary_order)) != 4:
        errors.append("boundary must list exactly four distinct ports in cyclic order")
    crossing_ids = [c.crossing_id for c in tangle.crossings]
    if any(not x for x in crossing_ids) or len(set(crossing_ids)) != len(crossing_ids):
        errors.append("crossing ids must be nonempty and unique")
    ports = set(tangle.boundary_order)
    halfedges: set[Endpoint] = set()
    halfedge_by_label: dict[str, Endpoint] = {}
    for c in tangle.crossings:
        if len(c.cyclic_order) != 4 or len(set(c.cyclic_order)) != 4:
            errors.append(f"{c.crossing_id}: cyclic order must contain four distinct halfedges")
        if len(c.over_pair) != 2 or len(set(c.over_pair)) != 2:
            errors.append(f"{c.crossing_id}: overpair must contain two distinct halfedges")
        elif not set(c.over_pair).issubset(set(c.cyclic_order)):
            errors.append(f"{c.crossing_id}: overpair is not contained in cyclic order")
        if len(c.over_pair) == 2 and set(c.over_pair).issubset(set(c.cyclic_order)) and len(c.cyclic_order) == 4:
            # At a transverse crossing, one strand occupies opposite positions.
            positions = {halfedge: i for i, halfedge in enumerate(c.cyclic_order)}
            i, j = (positions[h] for h in c.over_pair)
            if (i - j) % 4 != 2:
                errors.append(f"{c.crossing_id}: overpair must consist of opposite halfedges")
        if c.sign not in (-1, 1):
            errors.append(f"{c.crossing_id}: crossing sign must be +1 or -1")
        for h in c.cyclic_order:
            if h in halfedge_by_label:
                errors.append(f"halfedge label {h} must be globally unique")
            halfedge_by_label[h] = (c.crossing_id, h)
            halfedges.add((c.crossing_id, h))
    if len(halfedges) != 4 * len(tangle.crossings):
        errors.append("crossing halfedge labels are not globally unique")
    used: dict[Endpoint, int] = {}
    crossing_directions: dict[Endpoint, list[str]] = {}
    arc_ids: set[str] = set()
    for arc in tangle.arcs:
        if not arc.arc_id or arc.arc_id in arc_ids:
            errors.append("arc ids must be nonempty and unique")
        arc_ids.add(arc.arc_id)
        if arc.source == arc.target:
            errors.append(f"{arc.arc_id}: source and target must differ")
        for endpoint, direction in ((arc.source, "out"), (arc.target, "in")):
            kind, identifier = endpoint
            if kind == "crossing":
                if identifier not in halfedge_by_label:
                    errors.append(f"{arc.arc_id}: references unknown crossing halfedge {identifier}")
                else:
                    normalized = halfedge_by_label[identifier]
                    used[normalized] = used.get(normalized, 0) + 1
                    crossing_directions.setdefault(normalized, []).append(direction)
            elif kind == "port":
                if identifier not in ports:
                    errors.append(f"{arc.arc_id}: references unknown boundary port {identifier}")
                used[endpoint] = used.get(endpoint, 0) + 1
            else:
                errors.append(f"{arc.arc_id}: endpoint kind must be crossing or port")
    for crossing in tangle.crossings:
        if len(crossing.cyclic_order) == 4 and len(crossing.over_pair) == 2:
            opposite_pairs = (
                tuple(crossing.over_pair),
                tuple(h for h in crossing.cyclic_order if h not in crossing.over_pair),
            )
            for strand in opposite_pairs:
                directions = [
                    d for h in strand
                    for d in crossing_directions.get((crossing.crossing_id, h), [])
                ]
                if sorted(directions) != ["in", "out"]:
                    errors.append(
                        f"{crossing.crossing_id}: each strand must have one incoming and one outgoing halfedge"
                    )
    for h in halfedges:
        if used.get(h, 0) != 1:
            errors.append(f"crossing halfedge {h} must belong to exactly one oriented arc")
    for p in ports:
        if used.get(("port", p), 0) != 1:
            errors.append(f"boundary port {p} must belong to exactly one oriented arc")
    return errors


def boundary_orientation_signature(tangle: OrientedTangle) -> tuple[tuple[str, str], ...]:
    """Return the oriented endpoint data in the declared cyclic port order.

    'outgoing' means the oriented arc starts at the boundary port and enters
    the tangle disk; 'incoming' means it ends at the port.
    """
    by_port: dict[str, str] = {}
    for arc in tangle.arcs:
        if arc.source[0] == "port":
            by_port[arc.source[1]] = "outgoing"
        if arc.target[0] == "port":
            by_port[arc.target[1]] = "incoming"
    return tuple((port, by_port.get(port, "missing")) for port in tangle.boundary_order)


def boundary_connectivity_signature(tangle: OrientedTangle) -> tuple[tuple[str, str], ...]:
    """Trace oriented strands from outgoing boundary ports to incoming ports.

    At each crossing, continuation follows the opposite halfedge on the same
    strand. The result records the actual boundary pairing, not just endpoint
    directions. This is still a combinatorial invariant of the supplied
    transcription, not a proof of planar isotopy.
    """
    errors = validate_tangle(tangle)
    if errors:
        raise ValueError("invalid tangle: " + "; ".join(errors))

    crossing_partner: dict[str, Endpoint] = {}
    for crossing in tangle.crossings:
        order = crossing.cyclic_order
        for i, halfedge in enumerate(order):
            opposite = order[(i + 2) % 4]
            # Arc endpoints refer to globally unique halfedge labels.
            crossing_partner[halfedge] = ("crossing", opposite)

    outgoing: dict[Endpoint, OrientedArc] = {}
    for arc in tangle.arcs:
        outgoing[arc.source] = arc

    signature: list[tuple[str, str]] = []
    for start_port in tangle.boundary_order:
        start = ("port", start_port)
        if start not in outgoing:
            continue  # incoming boundary port
        current = outgoing[start]
        visited: set[str] = set()
        while True:
            if current.arc_id in visited:
                raise ValueError(
                    f"oriented path from boundary port {start_port} enters a cycle"
                )
            visited.add(current.arc_id)
            endpoint = current.target
            if endpoint[0] == "port":
                signature.append((start_port, endpoint[1]))
                break
            partner = crossing_partner[endpoint[1]]
            if partner not in outgoing:
                raise ValueError(
                    f"crossing continuation missing after {endpoint}"
                )
            current = outgoing[partner]
    return tuple(signature)


def closed_component_count(tangle: OrientedTangle) -> int:
    """Count closed oriented components in the supplied crossing-arc graph.

    Components meeting the boundary are excluded. The current data model
    represents closed components only when they contain at least one crossing;
    crossing-free circles need an explicit component/arc representation.
    """
    errors = validate_tangle(tangle)
    if errors:
        raise ValueError("invalid tangle: " + "; ".join(errors))

    crossing_partner: dict[str, str] = {}
    for crossing in tangle.crossings:
        order = crossing.cyclic_order
        for i, halfedge in enumerate(order):
            crossing_partner[halfedge] = order[(i + 2) % 4]

    outgoing: dict[Endpoint, OrientedArc] = {
        arc.source: arc for arc in tangle.arcs
    }
    visited: set[str] = set()
    count = 0

    for start_arc in tangle.arcs:
        if start_arc.arc_id in visited:
            continue
        current = start_arc
        component_arcs: set[str] = set()
        closed = False
        while current.arc_id not in component_arcs and current.arc_id not in visited:
            component_arcs.add(current.arc_id)
            endpoint = current.target
            if endpoint[0] == "port":
                break
            partner = crossing_partner[endpoint[1]]
            current = outgoing[("crossing", partner)]
        else:
            closed = current.arc_id in component_arcs
        visited.update(component_arcs)
        if closed:
            count += 1
    return count


def diagram_data_signature(tangle: OrientedTangle) -> tuple:
    """Encode the supplied oriented diagram data, ignoring arc IDs and cyclic start points.

    Crossing IDs and halfedge labels are treated as fixed transcription labels.
    At each crossing, cyclic rotations are identified, but reversal is not:
    reversal changes the orientation of the local rotation system. This is an
    exact-data signature, not a canonical graph-isomorphism or isotopy invariant.
    """
    errors = validate_tangle(tangle)
    if errors:
        raise ValueError("invalid tangle: " + "; ".join(errors))

    crossing_records = []
    for crossing in tangle.crossings:
        order = crossing.cyclic_order
        cyclic_rotations = tuple(order[i:] + order[:i] for i in range(4))
        normalized_rotation = min(cyclic_rotations)
        crossing_records.append((
            crossing.crossing_id,
            normalized_rotation,
            tuple(sorted(crossing.over_pair)),
            crossing.sign,
        ))

    arc_records = tuple(sorted((arc.source, arc.target) for arc in tangle.arcs))
    return (
        tuple(tangle.boundary_order),
        tuple(sorted(crossing_records)),
        arc_records,
    )


def diagram_data_errors(
    initial: OrientedTangle, final: OrientedTangle
) -> list[str]:
    """Compare complete encoded diagram data with fixed crossing/halfedge labels.

    Equality is stronger than matching boundary signatures, but it is not a
    Reidemeister-equivalence or isotopy decision procedure. Arc IDs and the
    choice of first element in each cyclic rotation are intentionally ignored.
    """
    errors: list[str] = []
    for label, tangle in (("initial", initial), ("final", final)):
        validation = validate_tangle(tangle)
        if validation:
            errors.append(f"{label} tangle is invalid: " + "; ".join(validation))
    if errors:
        return errors

    if initial.boundary_order != final.boundary_order:
        errors.append("cyclic boundary port order differs")

    initial_crossings = {
        record[0]: record[1:] for record in diagram_data_signature(initial)[1]
    }
    final_crossings = {
        record[0]: record[1:] for record in diagram_data_signature(final)[1]
    }
    if initial_crossings != final_crossings:
        errors.append("crossing rotation, over/under assignment, or sign data differs")

    if diagram_data_signature(initial)[2] != diagram_data_signature(final)[2]:
        errors.append("oriented arc incidence differs")
    return errors


def _canonical_diagram_encoding(tangle: OrientedTangle) -> tuple:
    """Canonicalize a small labelled-boundary diagram under internal relabelling.

    Boundary port names/order are fixed. Crossing IDs and halfedge labels are
    forgotten. At each crossing, cyclic rotations (but not reversal) are
    equivalent. This exhaustive canonicalizer is intended for small diagrams;
    its worst-case search grows factorially in the number of crossings.
    The caller should reserve this exact search for small, audited instances.
    """
    from itertools import permutations, product

    errors = validate_tangle(tangle)
    if errors:
        raise ValueError("invalid tangle: " + "; ".join(errors))

    crossings = tuple(tangle.crossings)
    n = len(crossings)
    if n == 0:
        arcs = tuple(sorted((arc.source, arc.target) for arc in tangle.arcs))
        return (tuple(tangle.boundary_order), (), arcs)

    best = None
    # Crossing order defines canonical crossing IDs. The cyclic shift at each
    # crossing defines canonical halfedge positions 0..3.
    for ordered_crossings in permutations(crossings):
        for shifts in product(range(4), repeat=n):
            endpoint_map: dict[Endpoint, Endpoint] = {}
            crossing_records = []
            for canonical_index, (crossing, shift) in enumerate(zip(ordered_crossings, shifts)):
                rotated = crossing.cyclic_order[shift:] + crossing.cyclic_order[:shift]
                for position, halfedge in enumerate(rotated):
                    endpoint_map[("crossing", halfedge)] = (
                        "crossing", f"c{canonical_index}:h{position}"
                    )
                over_positions = tuple(sorted(
                    position for position, halfedge in enumerate(rotated)
                    if halfedge in crossing.over_pair
                ))
                crossing_records.append((over_positions, crossing.sign))

            arc_records = []
            for arc in tangle.arcs:
                source = endpoint_map.get(arc.source, arc.source)
                target = endpoint_map.get(arc.target, arc.target)
                arc_records.append((source, target))
            candidate = (
                tuple(tangle.boundary_order),
                tuple(crossing_records),
                tuple(sorted(arc_records)),
            )
            if best is None or candidate < best:
                best = candidate
    return best


def combinatorial_isomorphic(
    initial: OrientedTangle, final: OrientedTangle
) -> bool:
    """Decide isomorphism of encoded oriented diagrams for small instances.

    The isomorphism fixes every named boundary port and its cyclic order,
    preserves orientation of arcs, crossing signs, over/under pairing, and
    orientation-preserving local rotations. Internal crossing and halfedge
    labels, as well as arc IDs, may be renamed. This is not an isotopy or
    Reidemeister-equivalence decision procedure.
    """
    return _canonical_diagram_encoding(initial) == _canonical_diagram_encoding(final)


def ribbon_surface_invariants(tangle: OrientedTangle) -> dict[str, int]:
    """Compute invariants of the orientable ribbon surface thickening the map.

    Crossing rotations give the vertex permutation sigma; each oriented arc
    gives an unoriented edge involution alpha on its two endpoint-darts.
    Boundary cycles are cycles of sigma composed with alpha. The thickened
    surface deformation-retracts to the graph, so chi = V-E and
    chi = 2*c - 2*g - b. This is a genus invariant of the supplied rotation
    system, not a certificate of an embedding in a disk with the prescribed
    outer boundary order.
    """
    errors = validate_tangle(tangle)
    if errors:
        raise ValueError("invalid tangle: " + "; ".join(errors))

    crossing_by_halfedge: dict[str, str] = {}
    sigma: dict[Endpoint, Endpoint] = {}
    vertices: set[tuple[str, str]] = set()
    for crossing in tangle.crossings:
        vertex = ("crossing", crossing.crossing_id)
        vertices.add(vertex)
        order = crossing.cyclic_order
        for i, halfedge in enumerate(order):
            crossing_by_halfedge[halfedge] = crossing.crossing_id
            sigma[("crossing", halfedge)] = ("crossing", order[(i + 1) % 4])
    for port in tangle.boundary_order:
        vertex = ("port", port)
        vertices.add(vertex)
        dart = ("port", port)
        sigma[dart] = dart

    alpha: dict[Endpoint, Endpoint] = {}
    parent = {vertex: vertex for vertex in vertices}

    def find(vertex):
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    def union(left, right):
        left_root, right_root = find(left), find(right)
        if left_root != right_root:
            parent[right_root] = left_root

    def endpoint_vertex(endpoint: Endpoint) -> tuple[str, str]:
        kind, label = endpoint
        if kind == "port":
            return ("port", label)
        return ("crossing", crossing_by_halfedge[label])

    for arc in tangle.arcs:
        alpha[arc.source] = arc.target
        alpha[arc.target] = arc.source
        union(endpoint_vertex(arc.source), endpoint_vertex(arc.target))

    # phi = sigma o alpha. Every endpoint-dart belongs to exactly one cycle.
    phi = {dart: sigma[alpha[dart]] for dart in alpha}
    unseen = set(phi)
    boundary_cycles = 0
    while unseen:
        boundary_cycles += 1
        start = next(iter(unseen))
        current = start
        while current in unseen:
            unseen.remove(current)
            current = phi[current]
        if current != start:
            raise ValueError("rotation/edge permutations do not form disjoint cycles")

    vertex_count = len(vertices)
    edge_count = len(tangle.arcs)
    component_count = len({find(vertex) for vertex in vertices})
    euler_characteristic = vertex_count - edge_count
    genus_numerator = 2 * component_count - boundary_cycles - euler_characteristic
    if genus_numerator < 0 or genus_numerator % 2:
        raise ValueError("rotation system does not yield a valid orientable ribbon-surface genus")
    genus = genus_numerator // 2
    return {
        "vertices": vertex_count,
        "edges": edge_count,
        "boundary_cycles": boundary_cycles,
        "components": component_count,
        "euler_characteristic": euler_characteristic,
        "genus": genus,
    }


def relative_boundary_errors(
    initial: OrientedTangle, final: OrientedTangle
) -> list[str]:
    """Check necessary oriented boundary conditions for relative-disk isotopy.

    Passing this test is necessary, not sufficient, for relative-boundary
    equivalence. It does not establish an isotopy or Reidemeister sequence.
    """
    errors: list[str] = []
    initial_errors = validate_tangle(initial)
    final_errors = validate_tangle(final)
    if initial_errors:
        errors.append("initial tangle is invalid: " + "; ".join(initial_errors))
    if final_errors:
        errors.append("final tangle is invalid: " + "; ".join(final_errors))
    if errors:
        return errors
    if initial.boundary_order != final.boundary_order:
        errors.append("cyclic boundary port order differs")
    if boundary_orientation_signature(initial) != boundary_orientation_signature(final):
        errors.append("oriented boundary endpoint signature differs")
    if boundary_connectivity_signature(initial) != boundary_connectivity_signature(final):
        errors.append("oriented boundary connectivity differs")
    if closed_component_count(initial) != closed_component_count(final):
        errors.append("closed component count differs")
    return errors


def require_valid_tangle(tangle: OrientedTangle) -> None:
    errors = validate_tangle(tangle)
    if errors:
        raise ValueError("; ".join(errors))

if __name__ == "__main__":
    print("Oriented tangle transcription checker ready; supply a transcription via the Python API.")
