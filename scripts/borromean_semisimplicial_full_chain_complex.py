#!/usr/bin/env python3
"""Stage 302: verify the full oriented chain complex C2 -> C1 -> C0."""
import json
from pathlib import Path

import borromean_semisimplicial_automorphisms as base
import borromean_semisimplicial_automorphism_group as group_data
import borromean_semisimplicial_cusp_orientation as orient
import borromean_semisimplicial_cusp_chain_action as chain_data
import borromean_strand_cusp_edge_orbits as cusp


def add(target, key, value):
    target[key] = target.get(key, 0) + value
    if target[key] == 0:
        del target[key]


def boundary_1():
    """Matrix d1: C1 -> C0, using low-to-high oriented edge basis."""
    result = {}
    for name in sorted(set(cusp.eid.values())):
        orbit = cusp.orbits[int(name[1:])-1]
        low, high = cusp.ends(orbit[0])
        result[name] = {low: -1, high: 1}
    return result


def boundary_2():
    """Matrix d2: C2 -> C1, using V[tv] order and coherent face_sign."""
    result = {}
    for tv in sorted(cusp.V):
        v0, v1, v2 = cusp.V[tv]
        chain = {}
        local_labels = cusp.labels(tv)
        for opposite_index, (start, finish, coefficient) in enumerate((
            (v1, v2, 1), (v0, v2, -1), (v0, v1, 1)
        )):
            # Parallel edges can share endpoints. Identify the edge by the
            # actual side occurrence (triangle, opposite local corner), not
            # by its endpoint pair.
            side_label = local_labels[opposite_index]
            name = cusp.eid[(tv, side_label)]
            canonical = tuple(sorted((start, finish)))
            sign = 1 if (start, finish) == canonical else -1
            add(chain, name, cusp.face_sign[tv] * coefficient * sign)
        result[tv] = chain
    return result


def map_c0(vertex_map, chain):
    out = {}
    for vertex, coeff in chain.items():
        add(out, vertex_map[vertex], coeff)
    return out


def map_c1(edge_map, vertex_map, chain):
    out = {}
    for edge, coeff in chain.items():
        target = edge_map[edge]
        sign = chain_data.edge_orientation_sign(edge, edge_map, vertex_map)
        add(out, target, coeff * sign)
    return out


def map_c2(triangle_map, triangle_signs, chain):
    out = {}
    for triangle, coeff in chain.items():
        add(out, triangle_map[triangle], coeff * triangle_signs[triangle])
    return out


def compose_boundary_1(chain):
    out = {}
    d1 = boundary_1()
    for edge, coeff in chain.items():
        for vertex, value in d1[edge].items():
            add(out, vertex, coeff * value)
    return out


def compose_boundary_2(chain):
    out = {}
    d2 = boundary_2()
    for triangle, coeff in chain.items():
        for edge, value in d2[triangle].items():
            add(out, edge, coeff * value)
    return out


def main():
    maps = group_data.enumerate_maps()
    assert len(maps) == 8
    edges = sorted(set(cusp.eid.values()))
    triangles = sorted(cusp.V)
    vertices = sorted({v for face in cusp.V.values() for v in face})
    assert (len(vertices), len(edges), len(triangles)) == (12, 36, 24)

    d1 = boundary_1()
    d2 = boundary_2()
    # Check d1*d2=0 as an independent chain-complex sanity check.
    for tri in triangles:
        assert compose_boundary_1(d2[tri]) == {}, ("d1d2 != 0", tri)

    records = []
    for index, mapping in enumerate(maps):
        tet, local = mapping
        vertex_map = base.induced_cusp_vertex_map(tet, local)
        edge_map = base.induced_edge_map(tet, local)
        triangle_map, triangle_signs, _ = orient.triangle_action(mapping, vertex_map)

        assert set(vertex_map) == set(vertices)
        assert set(vertex_map.values()) == set(vertices)
        assert set(edge_map) == set(edges)
        assert set(edge_map.values()) == set(edges)
        assert set(triangle_map) == set(triangles)
        assert set(triangle_map.values()) == set(triangles)

        # d1 F1 = F0 d1, checked on every basis edge.
        for edge in edges:
            lhs = compose_boundary_1(map_c1(edge_map, vertex_map, {edge: 1}))
            rhs = map_c0(vertex_map, d1[edge])
            assert lhs == rhs, ("d1 equivariance", index, edge, lhs, rhs)

        # d2 F2 = F1 d2, checked on every oriented basis triangle.
        for tri in triangles:
            lhs = map_c1(edge_map, vertex_map, d2[tri])
            rhs = compose_boundary_2(map_c2(triangle_map, triangle_signs, {tri: 1}))
            assert lhs == rhs, ("d2 equivariance", index, tri, lhs, rhs)

        records.append({
            "automorphism_index": index,
            "C0_vertex_permutation": {str(k): v for k, v in sorted(vertex_map.items())},
            "C1_edge_permutation": [
                {"source": edge, "target": edge_map[edge],
                 "orientation_sign": chain_data.edge_orientation_sign(edge, edge_map, vertex_map)}
                for edge in edges
            ],
            "C2_triangle_permutation": [
                {"source": list(tri), "target": list(triangle_map[tri]),
                 "orientation_sign": triangle_signs[tri]}
                for tri in triangles
            ],
            "d1_equivariance_on_all_36_edges": True,
            "d2_equivariance_on_all_24_triangles": True
        })

    payload = {
        "stage": 302,
        "status": "full_oriented_chain_complex_equivariance_verified",
        "chain_groups": {"rank_C0": 12, "rank_C1": 36, "rank_C2": 24},
        "boundary_operators": {
            "d1": "C1 -> C0; oriented edges from lower to higher global vertex",
            "d2": "C2 -> C1; coherent face orientation face_sign times the V[tv] ordering",
            "d1_after_d2_is_zero": True
        },
        "automorphism_group_order": 8,
        "automorphisms": records,
        "verification": {
            "all_8_C0_maps_are_permutations": True,
            "all_8_C1_maps_are_signed_permutations": True,
            "all_8_C2_maps_are_signed_permutations": True,
            "d1_F1_equals_F0_d1_for_all_basis_edges": True,
            "d2_F2_equals_F1_d2_for_all_basis_triangles": True,
            "all_boundary_squares_commute": True
        },
        "limits": [
            "The result concerns the oriented simplicial chain complex of the triangulated strand-cusp surface.",
            "It does not identify peripheral cycles with named Meilhan meridians.",
            "It does not establish hyperbolic-isometry realization or marked ambient isotopy."
        ],
        "verifier": "scripts/borromean_semisimplicial_full_chain_complex.py",
        "workflow_run": "pending"
    }
    Path("certificados").mkdir(exist_ok=True)
    Path("certificados/borromean_semisimplicial_full_chain_complex_stage302.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )
    print("Chain groups: C0=12, C1=36, C2=24")
    print("d1 o d2 = 0: PASS")
    print("Automorphisms checked:", len(records))
    print("d1 F1 = F0 d1 on all 36 edges, all 8 automorphisms: PASS")
    print("d2 F2 = F1 d2 on all 24 triangles, all 8 automorphisms: PASS")
    print("Stage 302 full chain-complex equivariance: PASS")


if __name__ == "__main__":
    main()
