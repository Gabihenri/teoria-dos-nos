#!/usr/bin/env python3
"""Stage 506: construct three integral meridian cocycles and all AW cup pairs.

The cocycles are obtained by dualizing the certified H1 meridian basis from
Stages 431/433. On a spanning-tree gauge, they vanish on tree edges and take
the dual coordinate values on chord edges. This is a genuine cocycle on the
full semisimplicial model because the Stage431 coordinate map annihilates
every 2-simplex relation.

For each ordered pair, compute the Alexander-Whitney product, verify it is a
2-cocycle, and solve the exact integral coboundary equation when possible.
"""
from collections import defaultdict
from pathlib import Path
import hashlib
import json

import sympy as sp
from sympy import Matrix, SparseMatrix
import borromean_semisimplicial_core as core
import borromean_stage431_integral_boundary_h1_maps as stage431

ROOT = Path(__file__).resolve().parents[1]
STAGE433 = ROOT / "certificados/borromean_stage433_boundary_torus_meridian_matching.json"
OUT = ROOT / "certificados/borromean_stage506_three_meridian_aw_products.json"


def main():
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
    assert len(chords) == 673 and len(tree) == 127
    chord_index = {edge: i for i, edge in enumerate(chords)}
    relations = stage431.face_relations(faces, groups, root_of, chord_index)
    relation_matrix = stage431.sparse_matrix_from_columns(len(chords), relations)
    C, H, denominator = stage431.integer_left_kernel_coordinate_map(relation_matrix)
    assert denominator == 1 and C.shape == (3, 673)
    assert C * relation_matrix == sp.zeros(3, 1248)

    cert433 = json.loads(STAGE433.read_text(encoding="utf-8"))
    meridian_columns = sp.Matrix.hstack(*[
        sp.Matrix(cert433["wirtinger_meridian_columns_in_stage431_basis"][f"m{i}"])
        for i in (1, 2, 3)
    ])
    assert abs(int(meridian_columns.det())) == 1
    dual = meridian_columns.inv()
    assert all(value.q == 1 for value in dual)

    tree_set = set(tree)
    cocycles = {}
    for i in (1, 2, 3):
        values = {}
        row = dual.row(i - 1) * C
        for edge in edges:
            if edge in tree_set:
                values[edge] = 0
            else:
                values[edge] = int(row[0, chord_index[edge]])
        assert len(values) == 800
        # Directly verify delta u_i = 0 on every 2-simplex.
        for face in faces:
            residual = sum(
                coefficient * values[edge]
                for edge, coefficient in boundaries[2][face].items()
            )
            assert residual == 0, (i, face, residual)
        cocycles[f"u{i}"] = values

    # Verify the cocycles evaluate as the Kronecker dual basis on the
    # three meridian columns. A meridian vector m_j has H1 coordinates
    # given by the j-th column of meridian_columns.
    period_matrix = dual * meridian_columns
    assert period_matrix == sp.eye(3)

    # Build the exact coboundary matrix C^1 -> C^2.
    edge_index = {edge: j for j, edge in enumerate(edges)}
    face_index = {face: i for i, face in enumerate(faces)}
    entries = {}
    for face in faces:
        i = face_index[face]
        for edge, coefficient in boundaries[2][face].items():
            entries[(i, edge_index[edge])] = int(coefficient)
    coboundary = SparseMatrix(len(faces), len(edges), entries)

    products = {}
    all_integral = True
    all_exact = True
    for i in (1, 2, 3):
        for j in (1, 2, 3):
            product = {}
            for face in faces:
                flag = groups[face][0]
                front = root_of[flag[:2]]
                back = root_of[flag[1:]]
                value = cocycles[f"u{i}"][front] * cocycles[f"u{j}"][back]
                product[face] = int(value)
            # AW product is a cocycle: delta(u_i cup u_j)=0.
            for tetrahedron in tetrahedra:
                residual = sum(
                    coefficient * product[face]
                    for face, coefficient in boundaries[3][tetrahedron].items()
                )
                assert residual == 0, (i, j, tetrahedron, residual)

            rhs = Matrix([product[face] for face in faces])
            solution, parameters = coboundary.gauss_jordan_solve(rhs)
            if parameters.rows:
                solution = solution.subs({parameter: 0 for parameter in parameters})
            common_denominator = 1
            for value in solution:
                common_denominator = sp.ilcm(common_denominator, int(value.q))
            assert coboundary * solution == rhs
            integral = common_denominator == 1
            all_integral = all_integral and integral
            all_exact = all_exact and True
            nonzero_product = sum(value != 0 for value in product.values())
            product_serialized = {
                str(face): value for face, value in product.items() if value
            }
            product_bytes = json.dumps(
                product_serialized, sort_keys=True, separators=(",", ":")
            ).encode("utf-8")
            products[f"u{i}_cup_u{j}"] = {
                "status": "integral_exact" if integral else "rational_exact_only",
                "nonzero_triangle_coefficients": nonzero_product,
                "product_sha256_sparse_coefficients": hashlib.sha256(product_bytes).hexdigest(),
                "primitive_common_denominator": int(common_denominator),
                "primitive_coefficients": [str(value) for value in solution],
                "coboundary_residual_identically_zero": True,
                "closed_on_all_576_tetrahedra": True
            }

    assert all_exact
    # Each meridian cup square should be zero in H2; each ordered mixed
    # product should also be exact for the Borromean link (pairwise linking 0).
    payload = {
        "stage": 506,
        "status": "all_nine_meridian_cup_products_exact",
        "model": {
            "simplex_counts": {"vertices": 128, "edges": 800, "triangles": 1248, "tetrahedra": 576},
            "spanning_tree_edges": 127,
            "chord_edges": 673
        },
        "cohomology_basis": {
            "source": "Stages 431 and 433: exact H1 coordinates and unimodular Wirtinger meridian basis",
            "construction": "dual rows of inverse meridian-coordinate matrix, represented in spanning-tree gauge",
            "period_matrix_on_m1_m2_m3": [[int(period_matrix[i,j]) for j in range(3)] for i in range(3)]
        },
        "cocycles": {
            name: {
                "edge_coefficients": len(values),
                "nonzero_edge_coefficients": sum(value != 0 for value in values.values()),
                "closed_on_all_1248_triangles": True
            } for name, values in cocycles.items()
        },
        "ordered_cup_products": products,
        "checks": {
            "meridian_basis_is_unimodular": True,
            "three_cocycles_are_integral": True,
            "period_matrix_is_identity": True,
            "all_three_cocycles_closed": True,
            "all_nine_aw_products_closed": True,
            "all_nine_aw_products_exact_over_Q": True,
            "all_nine_primitives_integral": all_integral
        },
        "limitations": [
            "The cochains are constructed from the certified algebraic H1 meridian basis and a spanning-tree gauge, not by an ambient marked isotopy.",
            "The calculation verifies pairwise products only; it does not construct the defining system or the triple Massey representative.",
            "The sign of the strand-cusp meridian relative to m1 still depends on the oriented peripheral marking; Stage433 identifies its homology line as -m1.",
            "The exact primitives depend on the chosen spanning-tree gauge and the zero-parameter solution convention."
        ],
        "verifier": "scripts/borromean_stage506_three_meridian_aw_products.py"
    }
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print("Three integral meridian cocycles: PASS")
    print("Period matrix on (m1,m2,m3): identity — PASS")
    print("Cocycle equations on 1,248 triangles: PASS")
    print("Nine Alexander-Whitney products closed on 576 tetrahedra: PASS")
    for name, result in products.items():
        print(name, result["status"], "nonzero=", result["nonzero_triangle_coefficients"],
              "primitive denominator=", result["primitive_common_denominator"])
    print("All nine products exact over Q: PASS")
    print("All nine primitives integral:", all_integral)
    print("Stage 506: PASS")


if __name__ == "__main__":
    main()
