#!/usr/bin/env python3
"""AH.7.372: explicit disk-and-band block decomposition of an orientable ribbon surface.

The input is a connected orientable rotation system (D, alpha, sigma).
Each sigma-cycle becomes a vertex 0-handle (a disk); each alpha-pair becomes
an untwisted rectangular 1-handle (band), attached along two disjoint boundary
intervals. This is the standard thickening construction, recorded explicitly
as a finite block/handle CW presentation.

The model records the attaching intervals and free sides. It does not collapse
the blocks to a single polygonal 2-cell or claim a canonical regular CW
structure in every non-regular quotient.
"""


def _cycles(p):
    if set(p.values()) != set(p):
        raise ValueError("mapping is not a permutation")
    unseen, result = set(p), []
    while unseen:
        start = min(unseen, key=repr)
        cur, cycle = start, []
        while cur in unseen:
            unseen.remove(cur)
            cycle.append(cur)
            cur = p[cur]
        if cur != start:
            raise ValueError("permutation orbit did not close")
        result.append(tuple(cycle))
    return tuple(result)


def build_block_decomposition(vertex_cycles, edge_pairs):
    if not vertex_cycles or not edge_pairs:
        raise ValueError("ribbon graph must contain vertices and edges")
    darts = [d for pair in edge_pairs for d in pair]
    if any(len(pair) != 2 or pair[0] == pair[1] for pair in edge_pairs):
        raise ValueError("each band must pair two distinct darts")
    if len(darts) != len(set(darts)):
        raise ValueError("each dart must occur in exactly one band")
    D = set(darts)

    sigma = {}
    vertex_of = {}
    for vi, cycle in enumerate(vertex_cycles):
        if not cycle:
            raise ValueError("empty vertex rotation")
        for i, dart in enumerate(cycle):
            if dart not in D or dart in sigma:
                raise ValueError("vertex rotations must partition the dart set")
            sigma[dart] = cycle[(i + 1) % len(cycle)]
            vertex_of[dart] = vi
    if set(sigma) != D:
        raise ValueError("vertex rotations do not cover every dart")

    alpha = {}
    for a, b in edge_pairs:
        alpha[a], alpha[b] = b, a
    if set(alpha) != D or any(alpha[alpha[d]] != d or alpha[d] == d for d in D):
        raise ValueError("alpha must be a fixed-point-free involution")

    # Connectivity of the underlying graph.
    adjacency = {i: set() for i in range(len(vertex_cycles))}
    for a, b in edge_pairs:
        u, v = vertex_of[a], vertex_of[b]
        adjacency[u].add(v)
        adjacency[v].add(u)
    reached, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v in adjacency[u] - reached:
            reached.add(v)
            stack.append(v)
    if len(reached) != len(vertex_cycles):
        raise ValueError("underlying ribbon graph must be connected")

    # A vertex disk has one attachment interval per incident dart, alternating
    # with one free boundary interval. The cyclic order is exactly sigma.
    vertex_disks = []
    for vi, cycle in enumerate(vertex_cycles):
        intervals = []
        for i, dart in enumerate(cycle):
            intervals.append({
                "dart": dart,
                "attachment_interval": ("vertex", vi, "attach", i),
                "following_free_arc": ("vertex", vi, "free", i),
            })
        vertex_disks.append({
            "vertex": vi,
            "rotation": list(cycle),
            "boundary_interval_count": 2 * len(cycle),
            "attachments": intervals,
        })

    # Each band is a rectangle. Its two short sides attach to the two dart
    # intervals; its two long sides remain exposed on the surface boundary.
    bands = []
    for ei, (a, b) in enumerate(edge_pairs):
        bands.append({
            "edge": ei,
            "darts": [a, b],
            "rectangle_sides": {
                "short_a": ("band", ei, "short", 0),
                "long_0": ("band", ei, "long", 0),
                "short_b": ("band", ei, "short", 1),
                "long_1": ("band", ei, "long", 1),
            },
            "attachments": [
                {"band_side": ("band", ei, "short", 0),
                 "vertex_interval": ("vertex", vertex_of[a], "attach",
                                     list(vertex_cycles[vertex_of[a]]).index(a)),
                 "dart": a},
                {"band_side": ("band", ei, "short", 1),
                 "vertex_interval": ("vertex", vertex_of[b], "attach",
                                     list(vertex_cycles[vertex_of[b]]).index(b)),
                 "dart": b},
            ],
            "free_sides": [
                ("band", ei, "long", 0),
                ("band", ei, "long", 1),
            ],
            "twist": "untwisted",
        })

    phi = {d: sigma[alpha[d]] for d in D}
    boundary_cycles = _cycles(phi)
    V, E, b = len(vertex_cycles), len(edge_pairs), len(boundary_cycles)
    chi = V - E
    numerator = 2 - b - chi
    if numerator < 0 or numerator % 2:
        raise ValueError("Euler data incompatible with connected orientable surface")
    genus = numerator // 2

    attachment_darts = [x["dart"] for disk in vertex_disks
                        for x in disk["attachments"]]
    band_darts = [d for band in bands for d in band["darts"]]
    if len(attachment_darts) != len(D) or set(attachment_darts) != D:
        raise AssertionError("vertex attachment intervals do not partition darts")
    if len(band_darts) != len(D) or set(band_darts) != D:
        raise AssertionError("band ends do not partition darts")

    return {
        "vertex_disks": vertex_disks,
        "bands": bands,
        "counts": {
            "darts": len(D), "vertices": V, "bands": E,
            "boundary_components": b, "euler_characteristic": chi,
            "genus": genus,
        },
        "boundary_cycles": [list(c) for c in boundary_cycles],
        "boundary_permutation": phi,
        "cellular_accounting": {
            "disk_blocks": V,
            "band_blocks": E,
            "attachment_intervals": 2 * E,
            "euler_characteristic": V + E - 2 * E,
            "explanation": "V disk 0-handles plus E band 1-handles; each band attaches along two intervals",
        },
        "topological_claim": (
            "standard orientable ribbon thickening: vertex disks in sigma order "
            "with untwisted bands attached at alpha-paired intervals"
        ),
        "scope": (
            "explicit disk-and-band handle/block decomposition of the ribbon "
            "surface; not yet a globally flattened polygonal CW quotient"
        ),
    }


def verify():
    examples = {
        "disk": ([("a",), ("b",)], [("a", "b")],
                 (2, 1, 1, 1, 0)),
        "annulus": ([("a", "b")], [("a", "b")],
                    (1, 1, 2, 0, 0)),
        "torus_one_vertex_two_bands": (
            [("a", "b", "A", "B")], [("a", "A"), ("b", "B")],
            (1, 2, 1, -1, 1)),
    }
    results = {}
    for name, (vertices, edges, expected) in examples.items():
        r = build_block_decomposition(vertices, edges)
        c = r["counts"]
        observed = (c["vertices"], c["bands"], c["boundary_components"],
                    c["euler_characteristic"], c["genus"])
        assert observed == expected, (name, observed, expected)
        assert r["cellular_accounting"]["euler_characteristic"] == c["euler_characteristic"]
        results[name] = c
    return {
        "examples": results,
        "block_checks": "every dart appears once as a vertex attachment and once as a band end",
        "scope": "disk-and-band decomposition; global polygonal CW flattening remains future work",
    }


if __name__ == "__main__":
    print(verify())
