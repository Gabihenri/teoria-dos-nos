#!/usr/bin/env python3
"""Validate a supplied rotation-system certificate for a local R3 diagram.

The checker validates a combinatorial embedding (not pixels). Crossings are
4-valent vertices with alternating opposite strand darts; six boundary ports
are 1-valent vertices. Edge pairings glue the 18 darts. The connected map
must be planar and all six port darts must lie on one common face, used as
the boundary face. It also checks strand paths and before/after port identity.

This is a structural certificate only: it does not prove that a source figure
has this transcription, nor that the embedding is supported in a geometric
disk in the original argument.
"""
from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class RotationState:
    crossing_vertices: tuple[str, str, str]
    port_ids: tuple[str, str, str, str, str, str]
    strand_by_port: tuple[tuple[str, str], ...]
    direction_by_port: tuple[tuple[str, int], ...]
    rotation: tuple[tuple[str, tuple[str, ...]], ...]
    edge_pairs: tuple[tuple[str, str], ...]
    strand_by_dart: tuple[tuple[str, str], ...]

@dataclass(frozen=True)
class PlanarR3Certificate:
    before: RotationState
    after: RotationState
    height_order: tuple[str, str, str]
    over_by_crossing: tuple[tuple[str, str], ...]
    sign_by_crossing: tuple[tuple[str, int], ...]

def _cycles(perm: dict[str, str]) -> list[tuple[str, ...]]:
    unseen = set(perm)
    out = []
    while unseen:
        start = next(iter(unseen)); cur = start; cyc = []
        while cur in unseen:
            unseen.remove(cur); cyc.append(cur); cur = perm[cur]
        if cur != start:
            raise ValueError("face permutation is not a disjoint cycle decomposition")
        out.append(tuple(cyc))
    return out

def _inspect(state: RotationState, label: str) -> tuple[list[str], list[tuple[str, ...]]]:
    errors: list[str] = []
    if len(state.crossing_vertices) != 3 or len(set(state.crossing_vertices)) != 3:
        return [f"{label}: exactly three distinct crossing vertices are required"], []
    if len(state.port_ids) != 6 or len(set(state.port_ids)) != 6:
        return [f"{label}: exactly six distinct boundary port IDs are required"], []
    vertices = set(state.crossing_vertices) | set(state.port_ids)
    if len(vertices) != 9:
        return [f"{label}: crossing and port vertex IDs must be disjoint"], []
    rot = dict(state.rotation)
    if len(rot) != len(state.rotation) or set(rot) != vertices:
        errors.append(f"{label}: rotation must define every crossing and port vertex exactly once")
        return errors, []
    if any(not isinstance(ds, tuple) or len(ds) != (4 if v in state.crossing_vertices else 1)
           for v, ds in rot.items()):
        errors.append(f"{label}: crossing vertices need degree 4 and port vertices degree 1")
        return errors, []
    all_darts = [d for ds in rot.values() for d in ds]
    if len(all_darts) != 18 or len(set(all_darts)) != 18:
        errors.append(f"{label}: rotation must contain 18 distinct darts")
        return errors, []
    pairs = state.edge_pairs
    mate: dict[str, str] = {}
    if len(pairs) != 9:
        errors.append(f"{label}: exactly nine graph edges are required")
    for pair in pairs:
        if len(pair) != 2 or pair[0] == pair[1] or pair[0] in mate or pair[1] in mate:
            errors.append(f"{label}: edge pairs must pair distinct darts exactly once")
            continue
        mate[pair[0]] = pair[1]; mate[pair[1]] = pair[0]
    if set(mate) != set(all_darts):
        errors.append(f"{label}: edge pairing must cover every rotation dart exactly once")
        return errors, []
    strand_map = dict(state.strand_by_dart)
    if len(strand_map) != len(state.strand_by_dart) or set(strand_map) != set(all_darts):
        errors.append(f"{label}: every dart must have exactly one strand label")
        return errors, []
    port_strand = dict(state.strand_by_port)
    port_direction = dict(state.direction_by_port)
    if set(port_strand) != set(state.port_ids) or set(port_direction) != set(state.port_ids):
        errors.append(f"{label}: each port needs a strand and an orientation")
        return errors, []
    if any(type(v) is not int or v not in (-1, 1) for v in port_direction.values()):
        errors.append(f"{label}: port directions must be +1 or -1")
    strand_labels = tuple(dict.fromkeys(port_strand[p] for p in state.port_ids))
    if len(strand_labels) != 3:
        errors.append(f"{label}: exactly three distinct strand labels are required")
    for strand in strand_labels:
        ps = [p for p in state.port_ids if port_strand[p] == strand]
        if len(ps) != 2 or sorted(port_direction[p] for p in ps) != [-1, 1]:
            errors.append(f"{label}/{strand}: requires exactly one incoming and one outgoing port")
    vertex_of = {d: v for v, ds in rot.items() for d in ds}
    for p in state.port_ids:
        d = rot[p][0]
        if strand_map[d] != port_strand[p]:
            errors.append(f"{label}/{p}: port dart strand label disagrees with its port")
    for v in state.crossing_vertices:
        ds = rot[v]
        labels = tuple(strand_map[d] for d in ds)
        if labels[0] != labels[2] or labels[1] != labels[3] or labels[0] == labels[1]:
            errors.append(f"{label}/{v}: opposite cyclic darts must be the two distinct crossing strands")
    # Stop before constructing strand adjacency if local port/crossing
    # labels are already inconsistent; malformed input must be rejected,
    # never allowed to trigger a KeyError during deeper traversal.
    if errors:
        return errors, []
    # Edge endpoints must belong to the same strand. Also require each
    # strand's induced graph to be one connected path from its two ports
    # through its two crossing vertices; matching labels alone is insufficient.
    for d, e in mate.items():
        if strand_map[d] != strand_map[e]:
            errors.append(f"{label}: edge joins darts with different strand labels")
    if errors:
        return errors, []
    for strand in strand_labels:
        strand_vertices = {v for v in vertices
                           if (v in state.port_ids and port_strand[v] == strand)
                           or (v in state.crossing_vertices
                               and any(strand_map[d] == strand for d in rot[v]))}
        strand_adj = {v: set() for v in strand_vertices}
        for d, e in mate.items():
            if strand_map[d] == strand:
                u, w = vertex_of[d], vertex_of[e]
                strand_adj[u].add(w); strand_adj[w].add(u)
        if len(strand_vertices) != 4:
            errors.append(f"{label}/{strand}: strand must contain two crossings and two ports")
            continue
        if any(len(neighbors) != (1 if v in state.port_ids else 2)
               for v, neighbors in strand_adj.items()):
            errors.append(f"{label}/{strand}: strand incidence must be a path with two port endpoints")
        reached = set(); todo = [next(iter(strand_vertices))]
        while todo:
            v = todo.pop()
            if v in reached: continue
            reached.add(v); todo.extend(strand_adj[v] - reached)
        if reached != strand_vertices:
            errors.append(f"{label}/{strand}: strand must be one connected path, not disjoint pieces")
    # Every crossing pair occurs exactly once, and each strand has a path
    # through its two crossings joining its two boundary ports.
    cross_strands = []
    for v in state.crossing_vertices:
        labels = {strand_map[d] for d in rot[v]}
        if len(labels) == 2:
            cross_strands.append(frozenset(labels))
    expected = {frozenset(pair) for pair in __import__("itertools").combinations(strand_labels, 2)}
    if set(cross_strands) != expected or len(cross_strands) != 3:
        errors.append(f"{label}: the three crossings must represent AB, AC and BC exactly once")
    if errors:
        return errors, []
    sigma = {}
    for v, ds in rot.items():
        for i, d in enumerate(ds):
            sigma[d] = ds[(i - 1) % len(ds)]
    phi = {d: sigma[mate[d]] for d in mate}
    faces = _cycles(phi)
    # Connectivity and Euler characteristic for the sphere embedding.
    adjacency = {v: set() for v in vertices}
    for d, e in mate.items():
        a, b = vertex_of[d], vertex_of[e]
        adjacency[a].add(b); adjacency[b].add(a)
    seen = set(); stack = [next(iter(vertices))]
    while stack:
        v = stack.pop()
        if v in seen: continue
        seen.add(v); stack.extend(adjacency[v] - seen)
    if seen != vertices:
        errors.append(f"{label}: rotation graph must be connected")
    if len(vertices) - len(pairs) + len(faces) != 2:
        errors.append(f"{label}: rotation system is not a planar sphere embedding")
    port_darts = {rot[p][0] for p in state.port_ids}
    common_faces = [face for face in faces if port_darts <= set(face)]
    if len(common_faces) != 1:
        errors.append(
            f"{label}: exactly one face must contain all six boundary port darts "
            f"(found {len(common_faces)})"
        )
    return errors, faces

def _boundary_order(state: RotationState, faces: list[tuple[str, ...]]) -> tuple[str, ...] | None:
    port_dart_to_id = {dict(state.rotation)[p][0]: p for p in state.port_ids}
    port_darts = set(port_dart_to_id)
    candidates = [face for face in faces if port_darts <= set(face)]
    if len(candidates) != 1:
        return None
    return tuple(port_dart_to_id[d] for d in candidates[0] if d in port_dart_to_id)

def _crossing_order_along_strand(state: RotationState, strand: str) -> tuple[str, ...]:
    """Return crossing-pair labels along a strand from its +1 to -1 port.

    Port convention: +1 is the initial endpoint and -1 the terminal
    endpoint in the chosen orientation of each strand.
    """
    rot = dict(state.rotation)
    labels = dict(state.strand_by_dart)
    port_strand = dict(state.strand_by_port)
    port_direction = dict(state.direction_by_port)
    vertex_of = {d: v for v, ds in rot.items() for d in ds}
    adjacency: dict[str, set[str]] = {}
    for d, e in state.edge_pairs:
        if labels[d] == strand:
            u, v = vertex_of[d], vertex_of[e]
            adjacency.setdefault(u, set()).add(v)
            adjacency.setdefault(v, set()).add(u)
    starts = [p for p in state.port_ids
              if port_strand[p] == strand and port_direction[p] == 1]
    if len(starts) != 1:
        return ()
    current = starts[0]
    previous = None
    visited = set()
    order = []
    while current not in visited:
        visited.add(current)
        if current in state.crossing_vertices:
            crossing_strands = {labels[d] for d in rot[current]}
            if len(crossing_strands) != 2:
                return ()
            order.append("".join(sorted(crossing_strands)))
        neighbors = adjacency.get(current, set()) - ({previous} if previous else set())
        if len(neighbors) != 1:
            break
        previous, current = current, next(iter(neighbors))
    if current not in state.port_ids or len(visited) != 4:
        return ()
    return tuple(order)


def _forward_dart_at_crossings(state: RotationState, strand: str) -> dict[str, str]:
    """Map each crossing on a strand to its dart pointing forward (+1 to -1)."""
    rot = dict(state.rotation)
    labels = dict(state.strand_by_dart)
    port_strand = dict(state.strand_by_port)
    port_direction = dict(state.direction_by_port)
    vertex_of = {d: v for v, ds in rot.items() for d in ds}
    mate = {d: e for d, e in state.edge_pairs}
    mate.update({e: d for d, e in state.edge_pairs})
    adjacency: dict[str, set[str]] = {}
    for d, e in state.edge_pairs:
        if labels[d] == strand:
            u, v = vertex_of[d], vertex_of[e]
            adjacency.setdefault(u, set()).add(v)
            adjacency.setdefault(v, set()).add(u)
    starts = [p for p in state.port_ids
              if port_strand[p] == strand and port_direction[p] == 1]
    if len(starts) != 1:
        return {}
    current = starts[0]
    previous = None
    forward: dict[str, str] = {}
    visited = set()
    while current not in visited:
        visited.add(current)
        neighbors = adjacency.get(current, set()) - ({previous} if previous else set())
        if current in state.crossing_vertices:
            if len(neighbors) != 1:
                return {}
            next_vertex = next(iter(neighbors))
            candidates = [d for d in rot[current]
                          if vertex_of[mate[d]] == next_vertex and labels[d] == strand]
            if len(candidates) != 1:
                return {}
            forward[current] = candidates[0]
        if len(neighbors) != 1:
            break
        previous, current = current, next(iter(neighbors))
    if current not in state.port_ids or len(visited) != 4:
        return {}
    return forward


def _determinant_sign_from_cyclic_order(cyclic: tuple[str, ...],
                                        forward_over: str,
                                        forward_under: str) -> int:
    """Return sign(det(t_over,t_under)) from four alternating CCW rays.

    Preconditions: cyclic lists the four outgoing rays counterclockwise;
    each strand occupies opposite positions; forward_over and forward_under
    are the rays in the chosen positive directions of their strands.
    """
    if len(cyclic) != 4 or len(set(cyclic)) != 4:
        raise ValueError("a transverse crossing needs four distinct cyclic rays")
    if forward_over not in cyclic or forward_under not in cyclic:
        raise ValueError("forward rays must belong to the cyclic crossing order")
    i_over = cyclic.index(forward_over)
    i_under = cyclic.index(forward_under)
    delta = (i_under - i_over) % 4
    if delta not in (1, 3):
        raise ValueError("forward rays must belong to distinct transverse strands")
    return 1 if delta == 1 else -1


def _oriented_crossing_sign(state: RotationState, crossing: str,
                            over_strand: str) -> int:
    """Compute sign(det(t_over,t_under)) from CCW rotation and oriented paths.

    The rotation tuple at every crossing is assumed to list outgoing darts
    counterclockwise in the positively oriented plane.
    """
    rot = dict(state.rotation)
    labels = dict(state.strand_by_dart)
    strands = {labels[d] for d in rot[crossing]}
    if len(strands) != 2 or over_strand not in strands:
        raise ValueError("crossing must contain two strands and a valid over-strand")
    under_strand = next(iter(strands - {over_strand}))
    forward_over = _forward_dart_at_crossings(state, over_strand).get(crossing)
    forward_under = _forward_dart_at_crossings(state, under_strand).get(crossing)
    if forward_over is None or forward_under is None:
        raise ValueError("cannot derive oriented tangent rays from port-to-port paths")
    cyclic = rot[crossing]
    # With alternating opposite rays, the determinant sign is fixed by
    # whether the forward under-ray is the next or previous CCW ray.
    return _determinant_sign_from_cyclic_order(cyclic, forward_over, forward_under)


def validate_planar_r3(cert: PlanarR3Certificate) -> list[str]:
    if not isinstance(cert, PlanarR3Certificate):
        return ["certificate must be a PlanarR3Certificate"]
    labels = set(dict(cert.before.strand_by_port).values())
    if len(cert.height_order) != 3 or set(cert.height_order) != labels:
        return ["height_order must contain each of the three strand labels exactly once"]
    errors1, faces_before = _inspect(cert.before, "before")
    errors2, faces_after = _inspect(cert.after, "after")
    errors = errors1 + errors2
    if errors: return errors
    for label, state in (("before", cert.before), ("after", cert.after)):
        if set(state.crossing_vertices) != set(cert.before.crossing_vertices):
            errors.append(f"{label}: crossing vertex identities must correspond")
    b, a = cert.before, cert.after
    if b.port_ids != a.port_ids:
        errors.append("before/after must preserve the six boundary port identities and cyclic order")
    order_before = _boundary_order(b, faces_before)
    order_after = _boundary_order(a, faces_after)
    if order_before is not None and order_after is not None:
        def cyclically_equal(x, y):
            return len(x) == len(y) and any(x == y[i:] + y[:i] for i in range(len(y)))
        if not cyclically_equal(order_before, order_after):
            errors.append("before/after change the oriented cyclic order of boundary ports")
    if dict(b.strand_by_port) != dict(a.strand_by_port) or dict(b.direction_by_port) != dict(a.direction_by_port):
        errors.append("before/after must preserve each port's strand and orientation")
    if dict(b.strand_by_dart) != dict(a.strand_by_dart):
        errors.append("before/after must preserve strand identity on corresponding darts")
    # R3 reverses the order of the two crossings along each oriented strand.
    for strand in cert.height_order:
        order_b = _crossing_order_along_strand(b, strand)
        order_a = _crossing_order_along_strand(a, strand)
        if len(order_b) != 2 or len(order_a) != 2:
            errors.append(f"{strand}: could not derive the two-crossing order from the oriented port-to-port path")
        elif order_b != tuple(reversed(order_a)):
            errors.append(f"{strand}: R3 must reverse the order of its two crossings along the oriented strand")
    if set(b.edge_pairs) == set(a.edge_pairs):
        errors.append("R3 fixture must change the local edge-to-port incidence, not be an identical map")
    over = dict(cert.over_by_crossing)
    signs = dict(cert.sign_by_crossing)
    if set(over) != set(b.crossing_vertices) or set(signs) != set(b.crossing_vertices):
        errors.append("each crossing needs declared over-strand and sign")
    for v in b.crossing_vertices:
        strands = {dict(b.strand_by_dart)[d] for d in dict(b.rotation)[v]}
        if over.get(v) not in strands:
            errors.append(f"{v}: declared over-strand is not incident to this crossing")
        if type(signs.get(v)) is not int or signs.get(v) not in (-1, 1):
            errors.append(f"{v}: crossing sign must be integer +1 or -1")
    for state_name, state in (("before", b), ("after", a)):
        rot = dict(state.rotation); labels = dict(state.strand_by_dart)
        for v in state.crossing_vertices:
            strands = {labels[d] for d in rot[v]}
            expected_over = min(strands, key=lambda s: cert.height_order.index(s))
            if over.get(v) != expected_over:
                errors.append(f"{state_name}/{v}: over-strand contradicts declared height order")
            try:
                computed = _oriented_crossing_sign(state, v, over.get(v))
                if signs.get(v) != computed:
                    errors.append(f"{state_name}/{v}: declared sign disagrees with the oriented determinant ({computed:+d})")
            except (KeyError, ValueError):
                errors.append(f"{state_name}/{v}: could not compute oriented crossing sign")
    for v in b.crossing_vertices:
        try:
            sign_b = _oriented_crossing_sign(b, v, over.get(v))
            sign_a = _oriented_crossing_sign(a, v, over.get(v))
            if sign_b != sign_a:
                errors.append(f"{v}: oriented crossing sign must be preserved by R3")
        except (KeyError, ValueError):
            pass
    return errors

def require_valid_planar_r3(cert: PlanarR3Certificate) -> None:
    errors = validate_planar_r3(cert)
    if errors:
        raise ValueError("; ".join(errors))
