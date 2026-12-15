#!/usr/bin/env python3
"""Enumerate simplicial automorphisms of the eight-tetrahedron pairing complex.

An automorphism is a tetrahedron permutation together with one S4 vertex
permutation on each tetrahedron, compatible with every paired-face map.
Propagation from tetrahedron 0 is exhaustive because the dual graph is
connected. The induced action on the strand-cusp H1 is measured using the
certified integral cocycles dual to (mu_s, lambda_s).
"""
from collections import defaultdict
from itertools import permutations
import json
from pathlib import Path

import borromean_semisimplicial_core as core
import borromean_strand_cusp_edge_orbits as cusp


def pairing_table():
    table = {}
    for tet, row in enumerate(core.ROWS):
        for face, raw in zip(core.FACES, row):
            target, image = core.parse(raw)
            table[(tet, face)] = (
                target, image, core.complete_face_map(face, image)
            )
    return table


def image_face(vertex_perm, face):
    return "".join(sorted(str(vertex_perm[int(v)]) for v in face))


def propagate(seed_target, seed_perm, table):
    tet_image = {0: seed_target}
    vertex_image = {0: tuple(seed_perm)}
    changed = True
    while changed:
        changed = False
        for tet, perm in list(vertex_image.items()):
            target_tet = tet_image[tet]
            for face in core.FACES:
                neighbor, _image, gluing = table[(tet, face)]
                target_face = image_face(perm, face)
                target_neighbor, _target_image, target_gluing = table[
                    (target_tet, target_face)
                ]
                forced_values = {
                    gluing[v]: target_gluing[perm[v]]
                    for v in map(int, face)
                }
                missing_source = next(
                    v for v in range(4) if v not in forced_values
                )
                missing_target = next(
                    v for v in range(4)
                    if v not in forced_values.values()
                )
                forced = [None] * 4
                for source, target in forced_values.items():
                    forced[source] = target
                forced[missing_source] = missing_target
                forced = tuple(forced)
                if neighbor in vertex_image:
                    if (vertex_image[neighbor] != forced
                            or tet_image[neighbor] != target_neighbor):
                        return None
                else:
                    vertex_image[neighbor] = forced
                    tet_image[neighbor] = target_neighbor
                    changed = True
    if len(vertex_image) != 8 or set(tet_image.values()) != set(range(8)):
        return None
    return tet_image, vertex_image


def ideal_cusp_partition(table):
    occurrences = [(t, v) for t in range(8) for v in range(4)]
    parent = {x: x for x in occurrences}

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a

    for (tet, face), (target, _image, gluing) in table.items():
        for v in map(int, face):
            union((tet, v), (target, gluing[v]))
    groups = defaultdict(list)
    for item in occurrences:
        groups[find(item)].append(item)
    ordered = sorted((set(g) for g in groups.values()), key=lambda g: min(g))
    cusp_of = {item: i for i, group in enumerate(ordered) for item in group}
    return ordered, cusp_of


def induced_cusp_vertex_map(tet_image, vertex_image):
    # cusp.V stores the 12 global link-vertex classes as endpoint incidences.
    result = {}
    for (tet, ideal_vertex), values in cusp.V.items():
        target_tet = tet_image[tet]
        target_ideal_vertex = vertex_image[tet][ideal_vertex]
        source_labels = cusp.labels((tet, ideal_vertex))
        target_labels = cusp.labels((target_tet, target_ideal_vertex))
        target_values = cusp.V[(target_tet, target_ideal_vertex)]
        for local_corner, global_id in zip(source_labels, values):
            mapped_corner = vertex_image[tet][local_corner]
            target_global_id = target_values[
                target_labels.index(mapped_corner)
            ]
            if global_id in result:
                assert result[global_id] == target_global_id
            result[global_id] = target_global_id
    assert set(result) == set(range(12))
    assert set(result.values()) == set(range(12))
    return result


def induced_edge_map(tet_image, vertex_image):
    result = {}
    for side, edge_name in cusp.eid.items():
        (tet, ideal_vertex), opposite = side
        target_side = (
            (tet_image[tet], vertex_image[tet][ideal_vertex]),
            vertex_image[tet][opposite],
        )
        result[edge_name] = cusp.eid[target_side]
    for orbit in cusp.orbits:
        images = {result[cusp.eid[side]] for side in orbit}
        assert len(images) == 1
    assert set(result.values()) == set(result)
    return result


def push_chain(chain, edge_map, vertex_map):
    output = defaultdict(int)
    for edge_name, coefficient in chain.items():
        old_orbit = cusp.orbits[int(edge_name[1:]) - 1]
        low, high = cusp.ends(old_orbit[0])
        mapped_low, mapped_high = vertex_map[low], vertex_map[high]
        target_name = edge_map[edge_name]
        target_orbit = cusp.orbits[int(target_name[1:]) - 1]
        target_ends = cusp.ends(target_orbit[0])
        assert set((mapped_low, mapped_high)) == set(target_ends)
        sign = 1 if (mapped_low, mapped_high) == target_ends else -1
        output[target_name] += sign * coefficient
    return {edge: value for edge, value in sorted(output.items()) if value}


def evaluate(cochain, chain):
    return sum(cochain[int(edge[1:]) - 1] * coefficient
               for edge, coefficient in chain.items())


def main():
    table = pairing_table()
    cusps, cusp_of = ideal_cusp_partition(table)
    assert sorted(map(len, cusps)) == [4, 4, 24]
    vertex_permutations = list(permutations(range(4)))
    automorphisms = {}
    for target in range(8):
        for initial_perm in vertex_permutations:
            result = propagate(target, initial_perm, table)
            if result is None:
                continue
            tet_image, vertex_image = result
            key = tuple(
                (tet_image[t], vertex_image[t]) for t in range(8)
            )
            automorphisms[key] = result

    assert len(automorphisms) == 8, len(automorphisms)
    cusp_actions = set()
    strand_stabilizer = 0
    crossing_swap_count = 0
    peripheral_actions = set()
    detailed = []
    strand_id = next(i for i, group in enumerate(cusps) if len(group) == 24)
    crossing_ids = [i for i, group in enumerate(cusps) if len(group) == 4]

    for tet_image, vertex_image in automorphisms.values():
        induced = []
        for group in cusps:
            image_ids = {
                cusp_of[(tet_image[t], vertex_image[t][v])]
                for t, v in group
            }
            assert len(image_ids) == 1
            induced.append(next(iter(image_ids)))
        assert induced[strand_id] == strand_id
        assert {induced[i] for i in crossing_ids} == set(crossing_ids)
        cusp_actions.add(tuple(induced))
        strand_stabilizer += 1
        if induced[crossing_ids[0]] == crossing_ids[1]:
            crossing_swap_count += 1

        vertex_map = induced_cusp_vertex_map(tet_image, vertex_image)
        edge_map = induced_edge_map(tet_image, vertex_image)
        image_mu = push_chain(cusp.mu, edge_map, vertex_map)
        image_lambda = push_chain(cusp.lam, edge_map, vertex_map)
        # The certified cocycles are dual to the ordered homology basis.
        matrix = (
            (evaluate(cusp.u_mu, image_mu),
             evaluate(cusp.u_mu, image_lambda)),
            (evaluate(cusp.u_lambda, image_mu),
             evaluate(cusp.u_lambda, image_lambda)),
        )
        determinant = (
            matrix[0][0] * matrix[1][1]
            - matrix[0][1] * matrix[1][0]
        )
        assert abs(determinant) == 1
        peripheral_actions.add(matrix)
        detailed.append({
            "tetrahedron_image": list(tet_image[t] for t in range(8)),
            "vertex_images": [list(vertex_image[t]) for t in range(8)],
            "cusp_permutation": list(induced),
            "peripheral_h1_matrix_rows": [list(matrix[0]), list(matrix[1])],
            "determinant": determinant,
        })

    assert cusp_actions == {
        tuple(range(3)),
        (crossing_ids[1], strand_id, crossing_ids[0]),
    }
    assert strand_stabilizer == 8
    assert crossing_swap_count == 4
    assert all(
        matrix[0][0] in (-1, 1) and matrix[0][1] == 0
        for matrix in peripheral_actions
    )

    payload = {
        "stage": 297,
        "status": "all_semisimplicial_pairing_automorphisms_exhaustively_enumerated",
        "method": {
            "seed": "image of tetrahedron 0 and its S4 vertex permutation",
            "propagation": "compatibility with every paired-face map",
            "exhaustiveness": "the tetrahedron dual graph is connected, so an automorphism is uniquely determined by the seed",
            "seed_cases": 8 * 24,
        },
        "counts": {
            "automorphisms": len(automorphisms),
            "knot_strand_cusp_stabilizer": strand_stabilizer,
            "crossing_circle_cusp_swap_automorphisms": crossing_swap_count,
        },
        "cusp_action": {
            "cusp_sizes": sorted(map(len, cusps)),
            "distinct_permutations": [list(x) for x in sorted(cusp_actions)],
            "knot_strand_cusp_fixed_by_all": True,
            "two_crossing_circle_cusps_swapped_by_some": True,
        },
        "peripheral_h1_action": [
            [list(row) for row in matrix]
            for matrix in sorted(peripheral_actions)
        ],
        "automorphisms": detailed,
        "limits": [
            "The enumeration concerns combinatorial automorphisms of the specified face-pairing complex.",
            "It does not identify any automorphism with a particular ambient symmetry of the embedded Borromean diagram.",
            "The peripheral matrices act on the homology basis (mu_s, lambda_s); they do not identify the knot-strand cusp with m1, m2, or m3.",
            "No claim is made that every homeomorphism of the underlying hyperbolic manifold is simplicial for this triangulation."
        ],
        "verifier": "scripts/borromean_semisimplicial_automorphisms.py",
        "workflow_run": "pending"
    }
    output = Path("certificados/borromean_semisimplicial_automorphisms_stage297.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("Seed cases (8 tetrahedra x 24 vertex permutations):", 192)
    print("Compatible semisimplicial automorphisms:", len(automorphisms))
    print("Cusp sizes:", sorted(map(len, cusps)))
    print("Knot-strand cusp fixed by all automorphisms: PASS")
    print("Crossing-circle cusps swapped by:", crossing_swap_count, "automorphisms")
    print("Distinct cusp permutations:", sorted(cusp_actions))
    print("Distinct peripheral H1 matrices:", sorted(peripheral_actions))
    print("Certificate:", output)


if __name__ == "__main__":
    main()
