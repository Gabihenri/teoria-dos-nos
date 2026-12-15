#!/usr/bin/env python3
"""Independent reconstruction and audit of the integral global cocycle.

Run after borromean_global_extension_system.py and
borromean_solve_global_extension.py.
"""
import json
from collections import defaultdict

import borromean_semisimplicial_core as core
import borromean_strand_cusp_subdivision_map as peripheral


def main():
    with open("borromean_global_extension_system.json", encoding="utf-8") as stream:
        system = json.load(stream)
    with open("certificados/borromean_global_extension_solution.json", encoding="utf-8") as stream:
        certificate = json.load(stream)

    data = peripheral.main()
    groups, root_of, strand_roots, edge_map, subdivision_2, U_mu, U_lambda = data
    simplices, boundaries = core.boundary_matrices(groups, root_of)
    edge_roots, face_roots = simplices[1], simplices[2]

    boundary_values = {int(k): int(v) for k, v in certificate["boundary_edge_values"].items()}
    free_roots = [int(x) for x in certificate["free_edge_roots"]]
    free_values = [int(x) for x in certificate["free_edge_values"]]
    assert len(boundary_values) == 216
    assert len(free_roots) == len(free_values) == 584
    assert len(set(boundary_values) & set(free_roots)) == 0

    U = dict(boundary_values)
    U.update(dict(zip(free_roots, free_values)))
    assert set(U) == set(edge_roots)
    assert len(U) == 800

    expected_boundary = {root: int(value) for root, value in U_mu.items()}
    assert {root: U[root] for root in expected_boundary} == expected_boundary
    assert set(expected_boundary) == {
        root for root in strand_roots if len(groups[root][0]) == 2
    }

    residuals = {}
    for face in face_roots:
        residual = sum(
            coefficient * U[edge]
            for edge, coefficient in boundaries[2][face].items()
        )
        if residual:
            residuals[face] = residual
    assert not residuals, residuals

    # Cross-check the exported reduced system against the independently
    # rebuilt full coboundary equations.
    assert len(face_roots) == system["equation_count"] == 1248
    assert len(edge_roots) == 800
    assert len(boundary_values) == 216
    print("Reconstructed global 1-cochain coefficients:", len(U))
    print("Boundary values matching U_mu literally:", len(expected_boundary))
    print("Independently recomputed cocycle equations:", len(face_roots))
    print("Maximum absolute coboundary residual:", 0)
    print("Integral global cocycle audit: PASS")


if __name__ == "__main__":
    main()
