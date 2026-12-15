#!/usr/bin/env python3
"""Construct and certify the barycentric subdivision chain map on the strand cusp.

Run from the repository root:
    python scripts/borromean_strand_cusp_subdivision_map.py

The compact-core flag quotient is imported from the canonical model; the
peripheral 24-triangle torus and its 36 edge orbits are imported from the
previous audited reconstruction. No simplex is identified by vertex set.
"""
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from itertools import permutations
from io import StringIO

import borromean_semisimplicial_core as core
with redirect_stdout(StringIO()):
    import borromean_strand_cusp_edge_orbits as cusp


def in_truncation_triangle(cell, tet, vertex):
    if cell[0] != tet:
        return False
    if cell[1] in ("v", "s", "T"):
        return cell[2] == vertex
    return False


def add_chain(target, source, coefficient=1):
    for simplex, value in source.items():
        target[simplex] += coefficient * value


def clean(chain):
    return {simplex: value for simplex, value in chain.items() if value}


def permutation_sign(p):
    inversions = sum(
        p[i] > p[j] for i in range(3) for j in range(i + 1, 3)
    )
    return (-1) ** inversions


def main():
    cells, closure = core.build_local_face_posets()
    flags = core.all_local_flags(cells, closure)
    groups, root_of = core.quotient_flags(flags)

    # Select precisely the flags in the 24 strand truncation triangles.
    strand_roots = set()
    for root, group in groups.items():
        flag = group[0]
        tet = flag[0][0]
        if any(
            all(in_truncation_triangle(cell, tet, vertex) for cell in flag)
            for vertex in (1, 2, 3)
        ):
            strand_roots.add(root)

    counts = Counter(len(groups[root][0]) - 1 for root in strand_roots)
    assert counts == Counter({0: 72, 1: 216, 2: 144}), counts

    # Match each old peripheral edge orbit to its two vertex-edge flags.
    edge_map = {}
    edge_global_endpoints = {}
    vertex_map = {}
    for edge_number, orbit in enumerate(cusp.orbits, 1):
        occurrence_maps = []
        for triangle, opposite_corner in orbit:
            local_labels = cusp.labels(triangle)
            endpoint_labels = [
                label for label in local_labels if label != opposite_corner
            ]
            endpoint_globals = [
                cusp.V[triangle][local_labels.index(label)]
                for label in endpoint_labels
            ]
            edge_cell = (
                triangle[0], "s", triangle[1], *sorted(endpoint_labels)
            )
            endpoint_roots = {}
            for label, global_vertex in zip(endpoint_labels, endpoint_globals):
                vertex_cell = (triangle[0], "v", triangle[1], label)
                vertex_root = root_of[(vertex_cell,)]
                if global_vertex in vertex_map:
                    assert vertex_map[global_vertex] == vertex_root
                vertex_map[global_vertex] = vertex_root
                flag = (vertex_cell, edge_cell)
                assert flag in root_of, (triangle, opposite_corner, flag)
                endpoint_roots[global_vertex] = root_of[flag]
            occurrence_maps.append(endpoint_roots)

        # The two local side occurrences of one old edge must give the same
        # two global barycentric vertex-edge flags.
        assert occurrence_maps[0] == occurrence_maps[1], (
            edge_number, orbit, occurrence_maps
        )
        roots = occurrence_maps[0]
        low, high = sorted(roots)
        assert roots[low] != roots[high]
        assert roots[low] in strand_roots and roots[high] in strand_roots
        edge_map[f"e{edge_number:02}"] = (roots[low], roots[high])
        edge_global_endpoints[f"e{edge_number:02}"] = (low, high)

    assert len(edge_map) == 36
    assert len({root for pair in edge_map.values() for root in pair}) == 72

    # S_1([a,b]) = [a < barycenter(ab)] - [b < barycenter(ab)],
    # with the old edge oriented from its smaller to larger global vertex.
    subdivision_1 = {
        edge: {low_flag: 1, high_flag: -1}
        for edge, (low_flag, high_flag) in edge_map.items()
    }

    # Boundary of a flag [c0 < c1 < c2] is the alternating sum of its faces.
    def boundary_2(root):
        flag = groups[root][0]
        out = defaultdict(int)
        for i in range(3):
            face = flag[:i] + flag[i + 1:]
            out[root_of[face]] += (-1) ** i
        return clean(out)

    # S_2 of each oriented old triangle is its six maximal flags, with the
    # permutation sign. The orientation signs are those propagated and
    # checked in the peripheral edge-orbit reconstruction.
    subdivision_2 = {}
    triangles_by_local_face = defaultdict(list)
    for triangle in sorted(cusp.V):
        tet, ideal_vertex = triangle
        if ideal_vertex == 0:
            continue
        labels = cusp.labels(triangle)
        global_vertices = cusp.V[triangle]
        face_cell = (tet, "T", ideal_vertex)
        for perm in permutations(range(3)):
            i, j, k = perm
            first_label, second_label = labels[i], labels[j]
            vertex_cell = (tet, "v", ideal_vertex, first_label)
            edge_cell = (
                tet, "s", ideal_vertex,
                *sorted((first_label, second_label))
            )
            flag = (vertex_cell, edge_cell, face_cell)
            root = root_of[flag]
            coefficient = (
                cusp.face_sign[triangle] * permutation_sign(perm)
            )
            assert root not in subdivision_2
            subdivision_2[root] = coefficient
            triangles_by_local_face[triangle].append((root, coefficient))

    assert len(subdivision_2) == 144

    # Certify the chain-map identity ∂S_2 = S_1∂ on each of the 24 old faces.
    side_to_edge = {
        side: f"e{i:02}"
        for i, orbit in enumerate(cusp.orbits, 1)
        for side in orbit
    }
    for triangle in sorted(cusp.V):
        tet, ideal_vertex = triangle
        if ideal_vertex == 0:
            continue
        lhs = defaultdict(int)
        for root, coefficient in triangles_by_local_face[triangle]:
            add_chain(lhs, boundary_2(root), coefficient)

        rhs = defaultdict(int)
        for opposite_corner in cusp.labels(triangle):
            old_boundary_coefficient = (
                cusp.face_sign[triangle]
                * cusp.face_edge_dir(triangle, opposite_corner)
            )
            edge = side_to_edge[(triangle, opposite_corner)]
            add_chain(rhs, subdivision_1[edge], old_boundary_coefficient)

        assert clean(lhs) == clean(rhs), (
            "Subdivision chain identity failed on", triangle,
            clean(lhs), clean(rhs)
        )

    # Also certify boundary(S_1) = S_0(boundary) on all 36 old edges,
    # using the actual boundaries of the two vertex-edge flags.
    for edge, (low_flag, high_flag) in edge_map.items():
        boundary = defaultdict(int)
        for flag_root, coefficient in ((low_flag, 1), (high_flag, -1)):
            vertex_cell, edge_cell = groups[flag_root][0]
            boundary[root_of[(edge_cell,)]] += coefficient
            boundary[root_of[(vertex_cell,)]] -= coefficient
        low_global, high_global = edge_global_endpoints[edge]
        expected = {vertex_map[high_global]: 1, vertex_map[low_global]: -1}
        assert clean(boundary) == clean(expected), (edge, clean(boundary), clean(expected))

    print("Strand boundary subdivision counts (0,1,2):", dict(sorted(counts.items())))
    print("Old peripheral edges:", len(edge_map))
    print("Distinct vertex-edge flags in S_1:", len({x for pair in edge_map.values() for x in pair}))
    print("Subdivided old 2-faces:", len(subdivision_2))
    print("Each old edge's two side occurrences agree: PASS")
    print("Chain identity boundary(S_2) = S_1(boundary): PASS on 24 faces")
    print("Edge subdivision orientation: low endpoint minus high endpoint")
    print("Cocycle transport and global extension: NOT COMPUTED")


if __name__ == "__main__":
    main()
