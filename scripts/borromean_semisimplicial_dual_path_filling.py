#!/usr/bin/env python3
"""Stage 317: construct an explicit integral 2-chain bounding the Stage 314 loop."""
from collections import defaultdict, deque
import json
from pathlib import Path
import sys

from sympy import Matrix, ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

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
    seen = {base}
    tree_edges = set()
    queue = deque([base])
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

    # Confirm that c is a cycle before solving its filling equation.
    d1c = defaultdict(int)
    for edge, coefficient in difference.items():
        source, target = edge_data[edge]
        d1c[source] -= coefficient
        d1c[target] += coefficient
    assert not {v: n for v, n in d1c.items() if n}

    A = Matrix.zeros(len(non_tree_edges), len(simplices[2]))
    for face, face_boundary in boundaries[2].items():
        j = face_col[face]
        for edge, coefficient in face_boundary.items():
            if edge in row:
                A[row[edge], j] = int(coefficient)
    c = Matrix.zeros(len(non_tree_edges), 1)
    for edge, coefficient in difference.items():
        if edge in row:
            c[row[edge], 0] = int(coefficient)

    # Smith decomposition: S*A*T = D. Solve D*y = S*c over Z,
    # then x = T*y gives A*x=c.
    dm = DomainMatrix.from_Matrix(A).convert_to(ZZ)
    D, S, T = smith_normal_decomp(dm)
    Dm, Sm, Tm = D.to_Matrix(), S.to_Matrix(), T.to_Matrix()
    rhs = Sm * c
    y = Matrix.zeros(A.cols, 1)
    rank = 0
    for i in range(min(Dm.rows, Dm.cols)):
        diagonal = int(Dm[i, i])
        if diagonal:
            rank += 1
            numerator = int(rhs[i, 0])
            assert numerator % diagonal == 0, "The cycle is not in the integral boundary lattice."
            y[i, 0] = numerator // diagonal
        else:
            assert rhs[i, 0] == 0, "Smith transformed system is inconsistent."
    for i in range(Dm.rows):
        if i >= min(Dm.rows, Dm.cols) or Dm[i, i] == 0:
            assert rhs[i, 0] == 0
    x = Tm * y
    assert A * x == c, "The projected integral filling equation failed."

    # Recover the actual 2-chain and independently check its full boundary.
    filling = {face: int(x[face_col[face], 0])
               for face in simplices[2] if x[face_col[face], 0] != 0}
    full_boundary = defaultdict(int)
    for face, coefficient in filling.items():
        for edge, edge_coefficient in boundaries[2][face].items():
            full_boundary[edge] += coefficient * int(edge_coefficient)
    full_boundary = {edge: value for edge, value in full_boundary.items() if value}
    assert full_boundary == difference, "Full chain boundary does not equal path difference."

    payload = {
        "stage": 317,
        "status": "explicit_integral_filling_chain_verified",
        "model": "compact semisimplicial Borromean core",
        "chain_groups": {"C0": 128, "C1": 800, "C2": 1248, "C3": 576},
        "equation": "boundary_2(C) = p_direct - p_alternate",
        "method": "Smith decomposition S*A*T=D over ZZ; solve D*y=S*c and set x=T*y; verify the full boundary in all 800 edge coordinates.",
        "checks": {
            "one_skeleton_connected": True,
            "spanning_tree_edges": 127,
            "cycle_coordinates": 673,
            "projected_boundary_matrix_shape": [673, 1248],
            "rank_projected_boundary": rank,
            "difference_cycle_closed": True,
            "projected_equation_exact": True,
            "full_boundary_equation_exact": True,
            "nonzero_2_simplex_coefficients": len(filling),
            "full_boundary_support": len(full_boundary),
        },
        "paths": {"direct_tetrahedra": direct_tets, "alternate_tetrahedra": alt_tets},
        "filling_2_chain": [
            {"simplex": [list(cell) for cell in face], "coefficient": coefficient}
            for face, coefficient in sorted(filling.items(), key=lambda item: repr(item[0]))
        ],
        "difference_1_chain": [
            {"simplex": [list(cell) for cell in edge], "coefficient": coefficient}
            for edge, coefficient in sorted(difference.items(), key=lambda item: repr(item[0]))
        ],
        "interpretation": "This is an explicit integral 2-chain in the finite semisimplicial chain complex whose boundary is the path-difference cycle. It certifies null-homology in the model, not null-homotopy in pi1.",
        "limitations": [
            "The filling is a singular/semisimplicial 2-chain, not necessarily an embedded disk.",
            "A 2-chain filling does not prove the loop is null-homotopic.",
            "No marked identification with a named Wirtinger meridian is asserted."
        ],
        "verifier": "scripts/borromean_semisimplicial_dual_path_filling.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Smith decomposition rank:", rank)
    print("Integral filling support:", len(filling))
    print("Projected equation A*x=c: PASS")
    print("Full boundary equals path difference: PASS")
    print("Stage 317 explicit filling chain: PASS")


if __name__ == "__main__":
    main()
