#!/usr/bin/env python3
"""AH.7.377: combinatorial surface audit and orientability classifier.

Input is a finite 2D polygonal CW presentation with explicit edge endpoints,
face attaching words [(edge_id, +/-1)], and optional boundary components.
The verifier checks edge incidence and vertex links before classifying the
connected compact surface. Orientability is solved by propagation of face
orientation signs across interior edges.
"""
from collections import defaultdict, deque


def _oriented_edge(edge_id, sign, edges):
    u, v = edges[edge_id]
    return (u, v) if sign == 1 else (v, u)


def _validate_and_build(complex_data):
    vertices = list(complex_data["vertices"])
    edges = complex_data["edges"]
    faces = complex_data["faces"]
    if len(vertices) != len(set(vertices)):
        raise ValueError("duplicate vertex identifiers")
    if len(edges) != len(set(edges)):
        raise ValueError("duplicate edge identifiers")
    vertex_set = set(vertices)
    for eid, endpoints in edges.items():
        if len(endpoints) != 2 or any(v not in vertex_set for v in endpoints):
            raise ValueError(f"edge {eid!r} has invalid endpoints")
    if not faces:
        raise ValueError("a 2D surface presentation must contain faces")

    incidence = defaultdict(list)
    face_boundaries = []
    for fi, word in enumerate(faces):
        if not word:
            raise ValueError(f"face {fi} has an empty attaching word")
        oriented = []
        for eid, sign in word:
            if eid not in edges or sign not in (-1, 1):
                raise ValueError(f"face {fi} has an invalid edge incidence")
            tail, head = _oriented_edge(eid, sign, edges)
            oriented.append((eid, sign, tail, head))
            incidence[eid].append((fi, sign))
        for i, item in enumerate(oriented):
            if item[3] != oriented[(i + 1) % len(oriented)][2]:
                raise ValueError(f"face {fi} attaching word is not a closed edge walk")
        face_boundaries.append(oriented)

    # Every edge of a compact 2-manifold has one (boundary) or two (interior)
    # incident face sides. Zero and >2 incidences are not surface points.
    boundary_edges, interior_edges = [], []
    for eid in edges:
        count = len(incidence[eid])
        if count == 1:
            boundary_edges.append(eid)
        elif count == 2:
            interior_edges.append(eid)
        else:
            raise ValueError(f"edge {eid!r} has {count} incident face sides; expected 1 or 2")

    # Connectedness of the 1-skeleton.
    adjacency = {v: set() for v in vertices}
    for u, v in edges.values():
        adjacency[u].add(v)
        adjacency[v].add(u)
    reached = set()
    components = []
    for start in vertices:
        if start in reached:
            continue
        reached.add(start)
        queue = [start]
        component = []
        while queue:
            u = queue.pop()
            component.append(u)
            for v in adjacency[u] - reached:
                reached.add(v)
                queue.append(v)
        components.append(component)
    if len(components) != 1:
        raise ValueError(f"presentation is not connected: {len(components)} components")

    # Vertex links: nodes are endpoint germs (edge, endpoint-index); each
    # face corner joins the incoming and outgoing germs at that vertex.
    link_adj = defaultdict(list)
    germ_vertex = {}
    for eid, (u, v) in edges.items():
        for endpoint_index, vertex in enumerate((u, v)):
            germ = (eid, endpoint_index)
            germ_vertex[germ] = vertex
            link_adj[germ]  # register even if no face corner uses it

    for oriented in face_boundaries:
        for i, current in enumerate(oriented):
            previous = oriented[i - 1]
            vertex = current[2]  # current outgoing edge tail
            incoming_eid = previous[0]
            outgoing_eid = current[0]
            incoming_head = previous[3]
            if incoming_head != vertex:
                raise AssertionError("face walk continuity lost")
            # Endpoint index 0 is the stored tail, 1 is stored head.
            incoming_sign = previous[1]
            outgoing_sign = current[1]
            # Incoming traversal ends at stored head for +1, stored tail for -1.
            # Outgoing traversal starts at stored tail for +1, stored head for -1.
            in_index = 1 if incoming_sign == 1 else 0
            out_index = 0 if outgoing_sign == 1 else 1
            gin, gout = (incoming_eid, in_index), (outgoing_eid, out_index)
            link_adj[gin].append(gout)
            link_adj[gout].append(gin)

    boundary_vertex_set = set()
    for eid in boundary_edges:
        boundary_vertex_set.update(edges[eid])

    for vertex in vertices:
        nodes = [g for g, v in germ_vertex.items() if v == vertex]
        if not nodes:
            raise ValueError(f"vertex {vertex!r} has empty link")
        # A loop edge has two distinct endpoint germs, as required.
        degrees = [len(link_adj[g]) for g in nodes]
        if any(d not in (1, 2) for d in degrees):
            raise ValueError(f"vertex {vertex!r} link has a branch or isolated germ")
        seen = set()
        link_components = 0
        for node in nodes:
            if node in seen:
                continue
            link_components += 1
            seen.add(node)
            stack = [node]
            while stack:
                x = stack.pop()
                for y in link_adj[x]:
                    if y not in seen:
                        seen.add(y)
                        stack.append(y)
        if link_components != 1:
            raise ValueError(f"vertex {vertex!r} link is disconnected")
        endpoints = sum(d == 1 for d in degrees)
        if vertex in boundary_vertex_set:
            if endpoints != 2:
                raise ValueError(f"boundary vertex {vertex!r} link is not an interval")
        elif endpoints != 0:
            raise ValueError(f"interior vertex {vertex!r} link is not a circle")

    # The boundary subcomplex must be a disjoint union of cycles.
    boundary_adjacency = defaultdict(list)
    for eid in boundary_edges:
        u, v = edges[eid]
        boundary_adjacency[u].append(eid)
        boundary_adjacency[v].append(eid)
    if any(len(es) != 2 for es in boundary_adjacency.values()):
        raise ValueError("boundary edges do not form disjoint circles")
    boundary_components = 0
    unseen = set(boundary_edges)
    edge_to_vertices = {e: edges[e] for e in boundary_edges}
    while unseen:
        boundary_components += 1
        first = unseen.pop()
        stack = [first]
        while stack:
            eid = stack.pop()
            for vertex in edge_to_vertices[eid]:
                for other in boundary_adjacency[vertex]:
                    if other in unseen:
                        unseen.remove(other)
                        stack.append(other)

    return {
        "vertices": vertices, "edges": edges, "faces": faces,
        "incidence": incidence, "boundary_edges": boundary_edges,
        "interior_edges": interior_edges,
        "boundary_components": boundary_components,
        "face_boundaries": face_boundaries,
    }


def classify_surface(complex_data):
    """Validate a connected compact surface and classify its orientability/genus."""
    data = _validate_and_build(complex_data)
    faces = data["faces"]
    signs = {}
    graph = defaultdict(list)
    for eid in data["interior_edges"]:
        (f1, s1), (f2, s2) = data["incidence"][eid]
        if f1 == f2:
            # A face may meet itself along an edge; the two sides are distinct.
            pass
        # For coherent orientations, induced signs along a shared edge cancel:
        # x2 = -x1*s1*s2 (since signs are +/-1 and reciprocal equals itself).
        relation = -s1 * s2
        graph[f1].append((f2, relation, eid))
        graph[f2].append((f1, relation, eid))

    for start in range(len(faces)):
        if start in signs:
            continue
        signs[start] = 1
        queue = deque([start])
        while queue:
            current = queue.popleft()
            for neighbor, relation, eid in graph[current]:
                required = signs[current] * relation
                if neighbor in signs:
                    if signs[neighbor] != required:
                        orientable = False
                        break
                else:
                    signs[neighbor] = required
                    queue.append(neighbor)
            else:
                continue
            break
        else:
            continue
        orientable = False
        break
    else:
        orientable = True

    V, E, F = len(data["vertices"]), len(data["edges"]), len(faces)
    chi = V - E + F
    b = data["boundary_components"]
    numerator = 2 - b - chi
    if orientable:
        if numerator < 0 or numerator % 2:
            raise AssertionError("orientable surface Euler data gives invalid genus")
        genus = numerator // 2
        classification = {"type": "orientable", "genus": genus}
    else:
        if numerator < 1:
            raise AssertionError("nonorientable surface Euler data gives invalid crosscap number")
        classification = {"type": "nonorientable", "crosscap_number": numerator}

    return {
        "connected": True,
        "is_compact_surface": True,
        "orientable": orientable,
        "classification": classification,
        "counts": {"vertices": V, "edges": E, "faces": F,
                   "boundary_components": b, "euler_characteristic": chi},
        "face_orientation_signs": signs if orientable else None,
        "method": "edge-incidence and vertex-link validation; face-orientation propagation",
        "scope": "finite connected compact 2-manifold presentations with polygonal attaching walks",
    }


def _polygon(prefix, n):
    vertices = [f"{prefix}v{i}" for i in range(n)]
    edges = [f"{prefix}e{i}" for i in range(n)]
    return {
        "vertices": vertices,
        "edges": {edges[i]: (vertices[i], vertices[(i + 1) % n]) for i in range(n)},
        "faces": [[(edge, 1) for edge in edges]],
    }


def _square_torus():
    # One vertex, two loop edges, one square face with word aba^-1b^-1.
    return {
        "vertices": ["v"],
        "edges": {"a": ("v", "v"), "b": ("v", "v")},
        "faces": [[("a", 1), ("b", 1), ("a", -1), ("b", -1)]],
    }


def _projective_plane():
    # One vertex, one loop edge, one 2-cell attached by aa.
    return {
        "vertices": ["v"],
        "edges": {"a": ("v", "v")},
        "faces": [[("a", 1), ("a", 1)]],
    }


def verify():
    disk = classify_surface(_polygon("d", 4))
    sphere_left, sphere_right = _polygon("l", 4), _polygon("r", 4)
    # Glue two disks by identifying their boundary; the resulting cell data
    # is represented directly as two faces sharing four edges oppositely.
    sphere = {
        "vertices": ["v0", "v1", "v2", "v3"],
        "edges": {f"e{i}": (f"v{i}", f"v{(i+1)%4}") for i in range(4)},
        "faces": [
            [(f"e{i}", 1) for i in range(4)],
            [(f"e{i}", -1) for i in reversed(range(4))],
        ],
    }
    torus = classify_surface(_square_torus())
    projective = classify_surface(_projective_plane())
    return {
        "disk": disk,
        "sphere": classify_surface(sphere),
        "torus": torus,
        "projective_plane": projective,
    }


if __name__ == "__main__":
    print(verify())
