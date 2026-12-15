#!/usr/bin/env python3
"""Stage 317: find and exactly verify an integral 2-chain bounding the path loop.

A sparse mixed-integer L1 minimization is used to find a compact candidate.
The solver output is never trusted as a certificate: all coefficients are
rounded only after integrality checks and the full 800-edge boundary is
recomputed with Python integers.
"""
from collections import defaultdict, deque
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix, csr_matrix, hstack, vstack

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import borromean_semisimplicial_core as core
import borromean_semisimplicial_dual_core_access_paths as dual
import borromean_semisimplicial_dual_path_homology as stage315

TARGET = (3, 1)
BLOCKED = frozenset((0, 3))
OUTPUT = ROOT / "certificados/borromean_stage317_explicit_filling_chain.json"


def main():
    cells, closure = core.build_local_face_posets()
    flags = core.all_local_flags(cells, closure)
    groups, root_of = core.quotient_flags(flags)
    simplices, boundaries = core.boundary_matrices(groups, root_of)
    assert tuple(len(simplices[d]) for d in range(4)) == (128, 800, 1248, 576)

    edge_data = {}
    adjacency_1 = defaultdict(list)
    for edge in simplices[1]:
        representative = groups[edge][0]
        source = root_of[(representative[0],)]
        target = root_of[(representative[1],)]
        for occurrence in groups[edge]:
            assert root_of[(occurrence[0],)] == source
            assert root_of[(occurrence[1],)] == target
        edge_data[edge] = (source, target)
        adjacency_1[source].append((target, edge))
        adjacency_1[target].append((source, edge))

    vertices = simplices[0]
    base = vertices[0]
    seen, tree_edges, queue = {base}, set(), deque([base])
    while queue:
        vertex = queue.popleft()
        for neighbor, edge in sorted(adjacency_1[vertex], key=lambda z: (repr(z[0]), repr(z[1]))):
            if neighbor not in seen:
                seen.add(neighbor)
                tree_edges.add(edge)
                queue.append(neighbor)
    assert len(seen) == 128 and len(tree_edges) == 127

    non_tree_edges = [edge for edge in simplices[1] if edge not in tree_edges]
    row = {edge: i for i, edge in enumerate(non_tree_edges)}
    face_col = {face: i for i, face in enumerate(simplices[2])}

    adjacency, _ = dual.build_dual_graph()
    direct_tets, direct_faces = dual.shortest_dual_path(adjacency, 0, TARGET[0])
    alt_tets, alt_faces = stage315.alternate_path(adjacency, 0, TARGET[0], BLOCKED)
    direct = stage315.path_chain(direct_tets, direct_faces, root_of)
    alternate = stage315.path_chain(alt_tets, alt_faces, root_of)
    difference = defaultdict(int)
    for edge, value in direct.items():
        difference[edge] += value
    for edge, value in alternate.items():
        difference[edge] -= value
    difference = {e: v for e, v in difference.items() if v}

    d1c = defaultdict(int)
    for edge, coefficient in difference.items():
        source, target = edge_data[edge]
        d1c[source] -= coefficient
        d1c[target] += coefficient
    assert not {v: n for v, n in d1c.items() if n}

    # Sparse projected boundary matrix A: Z^1248 -> Z^673.
    rr, cc, vv = [], [], []
    for face, face_boundary in boundaries[2].items():
        j = face_col[face]
        for edge, coefficient in face_boundary.items():
            if edge in row and coefficient:
                rr.append(row[edge])
                cc.append(j)
                vv.append(int(coefficient))
    A = coo_matrix((np.asarray(vv, dtype=np.int64), (rr, cc)),
                   shape=(len(non_tree_edges), len(simplices[2]))).tocsr()
    c = np.zeros(len(non_tree_edges), dtype=np.float64)
    for edge, coefficient in difference.items():
        if edge in row:
            c[row[edge]] = coefficient

    # Minimize ||x||_1 with integer x, using z >= |x|. Exact verification
    # below protects against all floating-point/MILP tolerances.
    m, n = A.shape
    I = csr_matrix((np.ones(n), (np.arange(n), np.arange(n))), shape=(n, n))
    Z = csr_matrix((n, n))
    constraints_matrix = vstack([
        hstack([A, csr_matrix((m, n))]),
        hstack([I, -I]),
        hstack([-I, -I])
    ], format="csr")
    lower = np.concatenate([c, np.full(2*n, -np.inf)])
    upper = np.concatenate([c, np.zeros(2*n)])
    objective = np.concatenate([np.zeros(n), np.ones(n)])
    integrality = np.concatenate([np.ones(n, dtype=np.int32), np.zeros(n, dtype=np.int32)])
    bounds = Bounds(
        np.concatenate([np.full(n, -np.inf), np.zeros(n)]),
        np.full(2*n, np.inf)
    )
    result = milp(
        c=objective,
        integrality=integrality,
        bounds=bounds,
        constraints=LinearConstraint(constraints_matrix, lower, upper),
        options={"time_limit": 240, "mip_rel_gap": 0.0, "presolve": True}
    )
    if result.x is None or result.status not in (0, 1):
        raise RuntimeError(f"MILP did not produce a feasible filling candidate: status={result.status}, message={result.message}")
    raw = result.x[:n]
    rounded = np.rint(raw).astype(np.int64)
    if np.max(np.abs(raw - rounded), initial=0.0) > 1e-7:
        raise AssertionError("MILP candidate is not integral within tolerance.")
    # Exact projected boundary verification using Python integer arithmetic.
    projected = [0] * m
    A_csc = A.tocsc()
    for j, coefficient in enumerate(rounded):
        if coefficient:
            start, end = A_csc.indptr[j], A_csc.indptr[j+1]
            for k in range(start, end):
                projected[int(A_csc.indices[k])] += int(A_csc.data[k]) * int(coefficient)
    target = [int(value) for value in c]
    assert projected == target, "Candidate fails exact projected equation A*x=c."

    filling = {face: int(rounded[face_col[face]])
               for face in simplices[2] if rounded[face_col[face]] != 0}
    full_boundary = defaultdict(int)
    for face, coefficient in filling.items():
        for edge, edge_coefficient in boundaries[2][face].items():
            full_boundary[edge] += coefficient * int(edge_coefficient)
    full_boundary = {edge: value for edge, value in full_boundary.items() if value}
    assert full_boundary == difference, "Full boundary does not equal path difference."

    payload = {
        "stage": 317,
        "status": "explicit_integral_filling_chain_verified",
        "model": "compact semisimplicial Borromean core",
        "chain_groups": {"C0": 128, "C1": 800, "C2": 1248, "C3": 576},
        "equation": "boundary_2(C) = p_direct - p_alternate",
        "method": "Sparse mixed-integer L1 search for integer coefficients, followed by exact Python-integer verification in all 800 edge coordinates.",
        "solver": {"name": "SciPy HiGHS MILP", "status": int(result.status), "message": str(result.message), "objective_l1": int(sum(abs(int(v)) for v in rounded))},
        "checks": {
            "one_skeleton_connected": True,
            "spanning_tree_edges": 127,
            "cycle_coordinates": 673,
            "projected_boundary_matrix_shape": [673, 1248],
            "difference_cycle_closed": True,
            "candidate_integral": True,
            "projected_equation_exact": True,
            "full_boundary_equation_exact": True,
            "nonzero_2_simplex_coefficients": len(filling),
            "full_boundary_support": len(full_boundary)
        },
        "paths": {"direct_tetrahedra": direct_tets, "alternate_tetrahedra": alt_tets},
        "filling_2_chain": [
            {"simplex": [list(cell) for cell in groups[face][0]], "coefficient": coefficient}
            for face, coefficient in sorted(filling.items(), key=lambda item: repr(item[0]))
        ],
        "difference_1_chain": [
            {"simplex": [list(cell) for cell in groups[edge][0]], "coefficient": coefficient}
            for edge, coefficient in sorted(difference.items(), key=lambda item: repr(item[0]))
        ],
        "interpretation": "An explicit integral 2-chain in the finite semisimplicial chain complex has the path-difference cycle as its boundary. This certifies null-homology in the model, not null-homotopy in pi1.",
        "limitations": [
            "The filling is a semisimplicial 2-chain, not necessarily an embedded disk.",
            "A 2-chain filling does not prove the loop is null-homotopic.",
            "No marked identification with a named Wirtinger meridian is asserted."
        ],
        "verifier": "scripts/borromean_semisimplicial_dual_path_filling.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Sparse MILP status:", result.status, result.message)
    print("Integral filling support:", len(filling))
    print("Projected equation A*x=c: PASS")
    print("Full boundary equals path difference: PASS")
    print("Stage 317 explicit filling chain: PASS")


if __name__ == "__main__":
    main()
