#!/usr/bin/env python3
"""Stage 507: explicit triple Massey cochain and boundary evaluation.

Uses the integral meridian cocycles and exact cup-product primitives from
Stage 506. With dP12=u1 cup u2 and dP23=u2 cup u3, the convention used here is
M = u1 cup P23 + P12 cup u3. Its coboundary cancels by the Leibniz rule.
The class is evaluated on exact fundamental 2-cycles of all three boundary
tori, obtained as primitive integral generators of ker(partial_2).
"""
from collections import defaultdict
from pathlib import Path
import hashlib
import json

import sympy as sp
from sympy import Matrix
import borromean_semisimplicial_core as core
import borromean_stage431_integral_boundary_h1_maps as stage431

ROOT = Path(__file__).resolve().parents[1]
CUP_CERT = ROOT / "certificados/borromean_stage506_three_meridian_aw_products.json"
STAGE433 = ROOT / "certificados/borromean_stage433_boundary_torus_meridian_matching.json"
OUT = ROOT / "certificados/borromean_stage507_triple_massey_boundary_evaluation.json"


def sha_int_list(values):
    return hashlib.sha256("\n".join(str(int(x)) for x in values).encode()).hexdigest()


def primitive_integer_kernel_vector(matrix):
    basis = matrix.nullspace()
    assert len(basis) == 1, f"Expected rank-one fundamental cycle lattice, got nullity {len(basis)}"
    vector = basis[0]
    denominator = 1
    for value in vector:
        denominator = sp.ilcm(denominator, int(value.q))
    integers = [int(value * denominator) for value in vector]
    from math import gcd
    from functools import reduce
    divisor = reduce(gcd, (abs(x) for x in integers), 0)
    assert divisor == 1 or divisor > 1
    integers = [x // divisor for x in integers]
    first = next(x for x in integers if x)
    if first < 0:
        integers = [-x for x in integers]
    return integers


def main():
    # Rebuild the same canonical cochain model and Stage506 meridian basis.
    cells, closure = core.build_local_face_posets()
    flags = core.all_local_flags(cells, closure)
    groups, root_of = core.quotient_flags(flags)
    simplices, boundaries = core.boundary_matrices(groups, root_of)
    vertices, edges, faces, tetrahedra = (
        sorted(simplices[d]) for d in range(4)
    )
    assert tuple(len(simplices[d]) for d in range(4)) == (128, 800, 1248, 576)

    global_ends = {}
    for edge in edges:
        flag = groups[edge][0]
        global_ends[edge] = (root_of[flag[:1]], root_of[flag[1:]])
    chords, cycles, tree = stage431.graph_cycles(vertices, edges, global_ends)
    chord_index = {edge: i for i, edge in enumerate(chords)}
    relations = stage431.face_relations(faces, groups, root_of, chord_index)
    relation_matrix = stage431.sparse_matrix_from_columns(len(chords), relations)
    C, H, denominator = stage431.integer_left_kernel_coordinate_map(relation_matrix)
    assert denominator == 1

    c433 = json.loads(STAGE433.read_text(encoding="utf-8"))
    meridian_columns = sp.Matrix.hstack(*[
        sp.Matrix(c433["wirtinger_meridian_columns_in_stage431_basis"][f"m{i}"])
        for i in (1, 2, 3)
    ])
    dual = meridian_columns.inv()
    assert abs(int(meridian_columns.det())) == 1
    tree_set = set(tree)
    meridian_cocycles = {}
    for i in (1, 2, 3):
        row = dual.row(i - 1) * C
        values = {
            edge: (0 if edge in tree_set else int(row[0, chord_index[edge]]))
            for edge in edges
        }
        for face in faces:
            assert sum(
                coefficient * values[edge]
                for edge, coefficient in boundaries[2][face].items()
            ) == 0
        meridian_cocycles[f"u{i}"] = values

    # Stage506 stores the exact primitive coefficients in sorted-edge order.
    cup_cert = json.loads(CUP_CERT.read_text(encoding="utf-8"))
    assert cup_cert["status"] == "all_nine_meridian_cup_products_exact"
    products = cup_cert["ordered_cup_products"]
    P12_values = [int(x) for x in products["u1_cup_u2"]["primitive_coefficients"]]
    P23_values = [int(x) for x in products["u2_cup_u3"]["primitive_coefficients"]]
    assert len(P12_values) == len(P23_values) == 800
    P12 = dict(zip(edges, P12_values))
    P23 = dict(zip(edges, P23_values))

    def aw(left, right):
        out = {}
        for face in faces:
            flag = groups[face][0]
            front = root_of[flag[:2]]
            back = root_of[flag[1:]]
            out[face] = int(left[front]) * int(right[back])
        return out

    # Convention: dP12=u1 cup u2, dP23=u2 cup u3.
    M1P23 = aw(meridian_cocycles["u1"], P23)
    P12M3 = aw(P12, meridian_cocycles["u3"])
    massey = {face: M1P23[face] + P12M3[face] for face in faces}

    # Directly check the defining equations and that the Massey representative is closed.
    for face in faces:
        assert sum(
            coefficient * P12[edge]
            for edge, coefficient in boundaries[2][face].items()
        ) == aw(meridian_cocycles["u1"], meridian_cocycles["u2"])[face]
        assert sum(
            coefficient * P23[edge]
            for edge, coefficient in boundaries[2][face].items()
        ) == aw(meridian_cocycles["u2"], meridian_cocycles["u3"])[face]
    for tetrahedron in tetrahedra:
        residual = sum(
            coefficient * massey[face]
            for face, coefficient in boundaries[3][tetrahedron].items()
        )
        assert residual == 0, (tetrahedron, residual)

    # The fundamental 2-cycle of each boundary torus is the primitive
    # integral generator of ker(partial_2) on its face set.
    bnd = stage431.boundary_roots(groups)
    components = stage431.boundary_components(groups, root_of, bnd)
    assert [len(component["faces"]) for component in components] == [24, 144, 24]
    labels = {1: "m2", 2: "m1", 3: "m3"}
    matches = {
        int(x["boundary_component"]): x
        for x in c433["boundary_component_matches"]
    }
    evaluations = []
    for component in components:
        cid = int(component["id"])
        comp_edges = sorted(component["edges"])
        comp_faces = sorted(component["faces"])
        edge_index = {edge: i for i, edge in enumerate(comp_edges)}
        face_index = {face: i for i, face in enumerate(comp_faces)}
        entries = {}
        for face in comp_faces:
            for edge, coefficient in boundaries[2][face].items():
                if edge in edge_index:
                    entries[(edge_index[edge], face_index[face])] = int(coefficient)
        boundary_matrix = sp.SparseMatrix(len(comp_edges), len(comp_faces), entries)
        fundamental = primitive_integer_kernel_vector(boundary_matrix)
        assert len(fundamental) == len(comp_faces)
        assert boundary_matrix * Matrix(fundamental) == sp.zeros(len(comp_edges), 1)
        # Every oriented face of a connected triangulated torus appears once
        # in a primitive fundamental cycle.
        assert all(abs(value) == 1 for value in fundamental)
        value = sum(
            massey[face] * coefficient
            for face, coefficient in zip(comp_faces, fundamental)
        )
        match = matches[cid]
        evaluations.append({
            "boundary_component": cid,
            "matched_meridian_line": labels[cid],
            "stage433_orientation_sign_to_meridian": int(match["orientation_sign"]),
            "cells": {"edges": len(comp_edges), "faces": len(comp_faces)},
            "fundamental_cycle_coefficients": fundamental,
            "fundamental_cycle_sha256": sha_int_list(fundamental),
            "massey_evaluation": int(value),
            "absolute_evaluation": abs(int(value))
        })

    vector = [item["massey_evaluation"] for item in evaluations]
    absolute = [abs(x) for x in vector]
    assert absolute == [0, 1, 1], (vector, absolute)
    assert abs(vector[1]) == abs(vector[2]) == 1
    assert vector[0] == 0

    sparse = {str(face): value for face, value in massey.items() if value}
    payload = {
        "stage": 507,
        "status": "integral_triple_massey_representative_verified",
        "convention": {
            "dP12": "u1 cup u2",
            "dP23": "u2 cup u3",
            "representative": "u1 cup P23 + P12 cup u3",
            "note": "With degree-one classes, the two Leibniz coboundary terms cancel."
        },
        "model": {"vertices":128,"edges":800,"triangles":1248,"tetrahedra":576},
        "defining_system": {
            "P12_primitive_denominator": int(products["u1_cup_u2"]["primitive_common_denominator"]),
            "P23_primitive_denominator": int(products["u2_cup_u3"]["primitive_common_denominator"]),
            "P12_sha256": sha_int_list(P12_values),
            "P23_sha256": sha_int_list(P23_values)
        },
        "massey_cochain": {
            "degree": 2,
            "nonzero_triangle_coefficients": len(sparse),
            "sparse_coefficients_sha256": hashlib.sha256(
                json.dumps(sparse, sort_keys=True, separators=(",", ":")).encode()
            ).hexdigest(),
            "closed_on_all_576_tetrahedra": True
        },
        "boundary_restriction": {
            "order": ["boundary 1 (m2)", "boundary 2 (m1)", "boundary 3 (m3)"],
            "raw_evaluation_vector": vector,
            "absolute_evaluation_vector": absolute,
            "primitive_nonzero_class": True,
            "components": evaluations
        },
        "checks": {
            "both_defining_coboundary_equations_verified": True,
            "massey_representative_is_closed": True,
            "three_boundary_fundamental_cycles_integral_and_primitive": True,
            "boundary_evaluation_absolute_vector_is_0_1_1": True,
            "nonzero_boundary_restriction_is_primitive": True
        },
        "limitations": [
            "Boundary fundamental-cycle orientations are normalized combinatorially by making the first nonzero face coefficient positive; their signs are not yet matched to the oriented longitude/meridian conventions of the diagram.",
            "Stage433 matches the three boundary meridian lines homologically, not by a complete based peripheral conjugacy.",
            "The computed cochain representative depends on the Stage506 spanning-tree gauge and primitive choice; the Massey class is independent because its indeterminacy is zero.",
            "This is a cochain-level realization on the compact semisimplicial model; it does not claim a new topological theorem or novelty."
        ],
        "verifier": "scripts/borromean_stage507_triple_massey_boundary_evaluation.py"
    }
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print("Defining-system equations: PASS")
    print("Triple Massey cocycle on all 576 tetrahedra: PASS")
    print("Boundary evaluations (boundary order m2,m1,m3):", vector)
    print("Absolute boundary evaluations:", absolute)
    print("Primitive nonzero boundary restriction: PASS")
    print("Stage 507: PASS")


if __name__ == "__main__":
    main()
