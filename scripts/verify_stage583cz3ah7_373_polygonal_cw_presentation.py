#!/usr/bin/env python3
"""AH.7.373: explicit polygonal CW presentation of an orientable ribbon thickening.

Each vertex disk is subdivided into alternating attachment edges A_d and free
boundary edges F_d. Each band is a rectangle with short sides attached to A_a
and A_b (orientation-reversing endpoint maps) and two exposed long sides L0,L1.
The quotient is represented by 0-cells (disk corners), 1-cells (A,F,L), and
2-cells (one per vertex disk and one per band), with attaching words.

The boundary graph is independently reconstructed from F and L edges and
compared with cycles of phi=sigma o alpha. This is a finite combinatorial
presentation, not a claim that the quotient is always a regular CW complex:
face attaching maps can revisit vertices or edges.
"""


def _cycles(p):
    if set(p.values()) != set(p):
        raise ValueError("mapping is not a permutation")
    unseen, result = set(p), []
    while unseen:
        start = min(unseen, key=repr)
        cur, cyc = start, []
        while cur in unseen:
            unseen.remove(cur)
            cyc.append(cur)
            cur = p[cur]
        if cur != start:
            raise ValueError("permutation orbit did not close")
        result.append(tuple(cyc))
    return tuple(result)


class _UnionFind:
    def __init__(self):
        self.parent = {}

    def add(self, x):
        self.parent.setdefault(x, x)

    def find(self, x):
        self.add(x)
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[rb] = ra


def build_polygonal_cw(vertex_cycles, edge_pairs):
    if not vertex_cycles or not edge_pairs:
        raise ValueError("ribbon graph must contain vertices and bands")
    darts = [d for pair in edge_pairs for d in pair]
    if any(len(pair) != 2 or pair[0] == pair[1] for pair in edge_pairs):
        raise ValueError("each band must pair two distinct darts")
    if len(darts) != len(set(darts)):
        raise ValueError("each dart must occur in exactly one band")
    D = set(darts)

    sigma, vertex_of, position = {}, {}, {}
    for vi, cyc in enumerate(vertex_cycles):
        if not cyc:
            raise ValueError("empty vertex rotation")
        for i, d in enumerate(cyc):
            if d not in D or d in sigma:
                raise ValueError("vertex rotations must partition the darts")
            sigma[d] = cyc[(i + 1) % len(cyc)]
            vertex_of[d], position[d] = vi, i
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

    # A vertex polygon has 2 deg(v) corners and alternating A_d, F_d edges.
    vertex_cells, zero_cells, one_cells, two_cells = [], [], [], []
    attach_edge = {}
    free_edge = {}
    corner_start, corner_end = {}, {}
    for vi, cyc in enumerate(vertex_cycles):
        corners = [("corner", vi, j) for j in range(2 * len(cyc))]
        zero_cells.extend(corners)
        boundary_word = []
        for i, d in enumerate(cyc):
            A = ("A", d)
            F = ("F", d)
            attach_edge[d], free_edge[d] = A, F
            corner_start[A], corner_end[A] = corners[2*i], corners[2*i+1]
            corner_start[F], corner_end[F] = corners[2*i+1], corners[(2*i+2) % len(corners)]
            one_cells.extend([A, F])
            boundary_word.extend([(A, 1), (F, 1)])
        vertex_cells.append({
            "cell": ("vertex_disk", vi),
            "corners": corners,
            "boundary_word": boundary_word,
        })
        two_cells.append(("vertex_disk", vi))

    # Attach rectangle short sides to A_d with reversed endpoint maps.
    # Its long sides connect start(A_a) to end(A_b), and start(A_b) to end(A_a).
    boundary_edges = []
    band_cells = []
    for ei, (a, b) in enumerate(edge_pairs):
        L0, L1 = ("L", ei, 0), ("L", ei, 1)
        a_start, a_end = corner_start[attach_edge[a]], corner_end[attach_edge[a]]
        b_start, b_end = corner_start[attach_edge[b]], corner_end[attach_edge[b]]
        # Short-side boundary orientation is opposite to disk attachment edge.
        # The quotient identifies the endpoints; no new corner 0-cells survive.
        corner_start[L0], corner_end[L0] = a_start, b_end
        corner_start[L1], corner_end[L1] = b_start, a_end
        one_cells.extend([L0, L1])
        boundary_edges.extend([
            {"cell": L0, "tail": a_start, "head": b_end, "kind": "band_long_side"},
            {"cell": L1, "tail": b_start, "head": a_end, "kind": "band_long_side"},
        ])
        band_cells.append({
            "cell": ("band_rectangle", ei),
            "darts": [a, b],
            "boundary_word": [
                (attach_edge[a], -1), (L0, 1),
                (attach_edge[b], -1), (L1, 1),
            ],
            "short_side_gluings": [
                {"band_short_side": ("band", ei, "short", 0),
                 "attachment_edge": attach_edge[a], "endpoint_map": "reversing"},
                {"band_short_side": ("band", ei, "short", 1),
                 "attachment_edge": attach_edge[b], "endpoint_map": "reversing"},
            ],
        })
        two_cells.append(("band_rectangle", ei))

    # Boundary consists precisely of all F_d and all L_epsilon edges.
    boundary_edges.extend([
        {"cell": free_edge[d], "tail": corner_start[free_edge[d]],
         "head": corner_end[free_edge[d]], "kind": "vertex_free_arc"}
        for d in D
    ])

    # The boundary graph is a 2-regular multigraph; count its connected cycles.
    incidence = {v: [] for v in zero_cells}
    for edge in boundary_edges:
        incidence[edge["tail"]].append(edge["cell"])
        incidence[edge["head"]].append(edge["cell"])
    if any(len(es) != 2 for es in incidence.values()):
        raise AssertionError("boundary graph is not 2-regular")
    edge_by_id = {e["cell"]: e for e in boundary_edges}
    unseen = set(edge_by_id)
    geometric_boundary_lengths = []
    while unseen:
        first = min(unseen, key=repr)
        edge = edge_by_id[first]
        start_vertex = edge["tail"]
        current_vertex = edge["head"]
        current_edge = first
        component_edges = []
        while True:
            if current_edge not in unseen:
                if current_vertex == start_vertex:
                    break
                raise AssertionError("boundary traversal met an earlier edge")
            unseen.remove(current_edge)
            component_edges.append(current_edge)
            candidates = [e for e in incidence[current_vertex] if e != current_edge]
            if len(candidates) != 1:
                raise AssertionError("boundary continuation is not unique")
            next_edge = candidates[0]
            next_record = edge_by_id[next_edge]
            current_vertex = (next_record["head"] if next_record["tail"] == current_vertex
                              else next_record["tail"])
            current_edge = next_edge
            if current_vertex == start_vertex and current_edge == first:
                break
        geometric_boundary_lengths.append(len(component_edges))

    phi = {d: sigma[alpha[d]] for d in D}
    phi_cycles = _cycles(phi)
    expected_lengths = sorted(2 * len(c) for c in phi_cycles)
    observed_lengths = sorted(geometric_boundary_lengths)
    if observed_lengths != expected_lengths:
        raise AssertionError(
            f"polygonal boundary disagrees with phi cycles: {observed_lengths} != {expected_lengths}"
        )

    # Euler characteristic of the explicit CW presentation.
    V0, E1, F2 = len(zero_cells), len(one_cells), len(two_cells)
    chi_cw = V0 - E1 + F2
    chi_ribbon = len(vertex_cycles) - len(edge_pairs)
    if chi_cw != chi_ribbon:
        raise AssertionError(f"CW Euler count {chi_cw} != ribbon count {chi_ribbon}")

    return {
        "cells": {
            "zero_cells": zero_cells,
            "one_cells": one_cells,
            "two_cells": two_cells,
            "counts": {"V0": V0, "E1": E1, "F2": F2, "chi": chi_cw},
        },
        "vertex_disk_faces": vertex_cells,
        "band_faces": band_cells,
        "boundary": {
            "edge_count": len(boundary_edges),
            "component_count": len(geometric_boundary_lengths),
            "component_edge_lengths": observed_lengths,
            "phi_cycle_lengths_refined": expected_lengths,
            "boundary_edges": boundary_edges,
        },
        "ribbon": {
            "vertices": len(vertex_cycles),
            "bands": len(edge_pairs),
            "boundary_components": len(phi_cycles),
            "euler_characteristic": chi_ribbon,
            "phi_cycles": [list(c) for c in phi_cycles],
        },
        "convention": (
            "disk polygon edges A_d,F_d; band face word A_a^-1 L0 A_b^-1 L1; "
            "short-side endpoint maps reverse; boundary uses F and L edges"
        ),
        "scope": (
            "explicit finite CW presentation by polygonal disk and band 2-cells; "
            "not necessarily regular because attaching maps may revisit cells"
        ),
    }


def verify():
    examples = {
        "disk": ([("a",), ("b",)], [("a", "b")], (4, 4, 2, 1, [4])),
        "annulus": ([("a", "b")], [("a", "b")], (4, 6, 2, 0, [2, 2])),
        "torus": ([("a", "b", "A", "B")], [("a", "A"), ("b", "B")],
                  (8, 12, 3, -1, [8])),
    }
    out = {}
    for name, (vertices, edges, expected) in examples.items():
        r = build_polygonal_cw(vertices, edges)
        c = r["cells"]["counts"]
        observed = (c["V0"], c["E1"], c["F2"], c["chi"],
                    r["boundary"]["component_edge_lengths"])
        assert observed == expected, (name, observed, expected)
        out[name] = {
            "cell_counts": c,
            "boundary_components": r["boundary"]["component_count"],
            "boundary_edge_lengths": r["boundary"]["component_edge_lengths"],
        }
    return {"examples": out, "scope": "explicit polygonal CW quotient with boundary-cycle cross-check"}


if __name__ == "__main__":
    print(verify())
