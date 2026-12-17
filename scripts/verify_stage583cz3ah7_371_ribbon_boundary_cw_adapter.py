#!/usr/bin/env python3
"""AH.7.371: extract an oriented boundary CW interface from ribbon cycles.

For a connected orientable ribbon patch (D, alpha, sigma), each cycle of
phi=sigma o alpha is a boundary component of its thickening. This module
turns each such cyclic dart orbit into an abstract polygonal boundary CW
circle: one boundary 1-cell per dart occurrence and one corner 0-cell between
successive occurrences.

This is boundary data only. It does not claim to construct the interior
2-cells of the thickened surface.
"""


def _cycles(permutation):
    if set(permutation.values()) != set(permutation):
        raise ValueError("mapping is not a permutation")
    unseen = set(permutation)
    result = []
    while unseen:
        start = min(unseen, key=repr)
        current, cycle = start, []
        while current in unseen:
            unseen.remove(current)
            cycle.append(current)
            current = permutation[current]
        if current != start:
            raise ValueError("permutation orbit did not close")
        result.append(tuple(cycle))
    return tuple(result)


def extract_boundary_cw(vertex_cycles, edge_pairs):
    """Return a polygonal CW circle for each ribbon boundary cycle."""
    if not vertex_cycles or not edge_pairs:
        raise ValueError("ribbon patch must have vertices and edges")
    darts = [d for pair in edge_pairs for d in pair]
    if any(len(pair) != 2 or pair[0] == pair[1] for pair in edge_pairs):
        raise ValueError("each edge must pair two distinct darts")
    if len(darts) != len(set(darts)):
        raise ValueError("each dart must belong to exactly one edge")
    D = set(darts)

    sigma = {}
    for cycle in vertex_cycles:
        if not cycle:
            raise ValueError("empty vertex rotation")
        for i, dart in enumerate(cycle):
            if dart not in D or dart in sigma:
                raise ValueError("vertex cycles must partition the dart set")
            sigma[dart] = cycle[(i + 1) % len(cycle)]
    if set(sigma) != D:
        raise ValueError("vertex cycles do not cover all darts")

    alpha = {}
    for a, b in edge_pairs:
        alpha[a], alpha[b] = b, a
    if set(alpha) != D or any(alpha[alpha[d]] != d or alpha[d] == d for d in D):
        raise ValueError("alpha must be a fixed-point-free involution")

    phi = {d: sigma[alpha[d]] for d in D}
    boundary_cycles = _cycles(phi)
    components = []
    used_edges = set()
    for component_index, cycle in enumerate(boundary_cycles):
        if not cycle:
            raise ValueError("boundary cycle cannot be empty")
        corners = [("corner", component_index, i) for i in range(len(cycle))]
        sides = []
        for i, dart in enumerate(cycle):
            if dart in used_edges:
                raise ValueError("a dart occurs in multiple boundary components")
            used_edges.add(dart)
            sides.append({
                "dart": dart,
                "edge_id": ("boundary_edge", component_index, i),
                "tail_corner": corners[i],
                "head_corner": corners[(i + 1) % len(cycle)],
            })
        components.append({
            "component": component_index,
            "darts": list(cycle),
            "corners": corners,
            "edges": sides,
            "vertices_count": len(corners),
            "edges_count": len(sides),
            "euler_characteristic": 0,
        })
    if used_edges != D:
        raise AssertionError("boundary cycles do not cover all darts")
    return {
        "boundary_components": components,
        "component_count": len(components),
        "total_boundary_edges": sum(x["edges_count"] for x in components),
        "total_boundary_vertices": sum(x["vertices_count"] for x in components),
        "boundary_permutation": phi,
        "scope": "oriented boundary 1-complex only; no interior CW faces are inferred",
    }


def reverse_pairing(left_component, right_component, offset=0):
    """Pair equal-length boundary polygons by an orientation-reversing map."""
    left = left_component["edges"]
    right = right_component["edges"]
    if len(left) != len(right):
        raise ValueError("boundary polygons require a common subdivision")
    n = len(left)
    if not isinstance(offset, int) or not 0 <= offset < n:
        raise ValueError("invalid cyclic offset")
    pairs = []
    for i in range(n):
        j = (offset - i) % n
        # The left edge's tail is identified with the right edge's head,
        # and its head with the right edge's tail.
        pairs.append({
            "left_dart": left[i]["dart"],
            "right_dart": right[j]["dart"],
            "left_tail_to_right_head": [left[i]["tail_corner"], right[j]["head_corner"]],
            "left_head_to_right_tail": [left[i]["head_corner"], right[j]["tail_corner"]],
        })
    if len({p["left_dart"] for p in pairs}) != n or len({p["right_dart"] for p in pairs}) != n:
        raise AssertionError("boundary pairing is not bijective")
    return pairs


def verify():
    # AH.7.367's disk: two vertex discs joined by one band.
    disk = extract_boundary_cw([("a",), ("b",)], [("a", "b")])
    assert disk["component_count"] == 1
    assert disk["total_boundary_edges"] == 2
    assert disk["total_boundary_vertices"] == 2

    # AH.7.367's annulus: one vertex disc with one untwisted loop band.
    annulus = extract_boundary_cw([("a", "b")], [("a", "b")])
    assert annulus["component_count"] == 2
    assert annulus["total_boundary_edges"] == 2
    assert annulus["total_boundary_vertices"] == 2

    # Pair the two boundary circles of the annulus with themselves as
    # abstract interfaces; this tests the combinatorial reversal map only.
    first, second = annulus["boundary_components"]
    pairing = reverse_pairing(first, second, offset=0)
    assert len(pairing) == 1
    return {
        "disk": {
            "boundary_components": disk["component_count"],
            "boundary_edges": disk["total_boundary_edges"],
            "boundary_vertices": disk["total_boundary_vertices"],
        },
        "annulus": {
            "boundary_components": annulus["component_count"],
            "boundary_edges": annulus["total_boundary_edges"],
            "boundary_vertices": annulus["total_boundary_vertices"],
        },
        "annulus_component_pairing_count": len(pairing),
        "scope": (
            "extracts polygonal boundary CW interfaces from ribbon cycles and "
            "pairs equal subdivisions; does not build the interior CW structure "
            "or assert that gluing arbitrary ribbon patches is now solved"
        ),
    }


if __name__ == "__main__":
    print(verify())
