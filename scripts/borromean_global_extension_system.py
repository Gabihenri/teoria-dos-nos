#!/usr/bin/env python3
"""Assemble the exact integral cochain-extension system for the strand cusp.

Run from repository root:
    python scripts/borromean_global_extension_system.py

This script does not claim to solve the integer system. It marks the 216
strand-boundary edges, fixes their values to the last-vertex pullback U_mu,
and exports the 1248 cocycle equations in 584 remaining edge variables.
"""
from collections import Counter
import json

import borromean_semisimplicial_core as core
import borromean_strand_cusp_subdivision_map as peripheral


def main():
    data = peripheral.main()
    groups, root_of, strand_roots, edge_map, subdivision_2, U_mu, U_lambda = data

    simplices, boundaries = core.boundary_matrices(groups, root_of)
    edges = simplices[1]
    faces = simplices[2]
    assert len(edges) == 800
    assert len(faces) == 1248

    strand_boundary_edges = {
        root for root in strand_roots if len(groups[root][0]) == 2
    }
    strand_boundary_faces = {
        root for root in strand_roots if len(groups[root][0]) == 3
    }
    assert len(strand_boundary_edges) == 216
    assert len(strand_boundary_faces) == 144
    assert set(U_mu) == strand_boundary_edges

    free_edges = [root for root in edges if root not in strand_boundary_edges]
    assert len(free_edges) == 584
    free_index = {root: i for i, root in enumerate(free_edges)}

    equations = []
    for face in faces:
        row = {}
        rhs = 0
        for edge, coefficient in boundaries[2][face].items():
            if edge in strand_boundary_edges:
                rhs -= coefficient * U_mu[edge]
            else:
                row[free_index[edge]] = row.get(free_index[edge], 0) + coefficient
        row = {i: value for i, value in row.items() if value}
        equations.append((row, rhs))

    nonzeros = sum(len(row) for row, _ in equations)
    assert len(equations) == 1248
    assert all(abs(value) <= 1 for row, _ in equations for value in row.values())

    # The 144 equations belonging to boundary triangles must already hold
    # with the prescribed boundary values; no free edge occurs in them.
    for face in strand_boundary_faces:
        row, rhs = equations[faces.index(face)]
        assert not row
        assert rhs == 0, (face, rhs)

    system = {
        "description": "delta U = 0 with U|_strand_boundary = U_mu",
        "coefficient_ring": "Z",
        "simplex_counts": {"vertices": 128, "edges": 800, "faces": 1248, "tetrahedra": 576},
        "boundary_strand_counts": {"vertices": 72, "edges": 216, "faces": 144},
        "unknown_edge_count": len(free_edges),
        "equation_count": len(equations),
        "matrix_nonzero_count": nonzeros,
        "free_edge_roots": free_edges,
        "boundary_edge_values": {str(root): int(U_mu[root]) for root in strand_boundary_edges},
        "equations": [
            {"coefficients": row, "rhs": rhs}
            for row, rhs in equations
        ],
    }
    with open("borromean_global_extension_system.json", "w", encoding="utf-8") as stream:
        json.dump(system, stream, indent=2)

    print("Core simplices (0,1,2,3):", tuple(len(simplices[d]) for d in range(4)))
    print("Strand boundary simplices (0,1,2):", (72, len(strand_boundary_edges), len(strand_boundary_faces)))
    print("Fixed boundary edge values:", len(U_mu))
    print("Free interior/non-strand edge variables:", len(free_edges))
    print("Integral cocycle equations:", len(equations))
    print("Coefficient matrix nonzeros:", nonzeros)
    print("Boundary-face equations verified identically:", len(strand_boundary_faces))
    print("Exported: borromean_global_extension_system.json")
    print("Integer solution: NOT COMPUTED")


if __name__ == "__main__":
    main()
