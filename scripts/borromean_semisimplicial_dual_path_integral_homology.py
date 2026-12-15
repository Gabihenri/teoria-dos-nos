#!/usr/bin/env python3
"""Stage 316: compute integral H1 and test the Stage 314 loop class.

The spanning-tree projection identifies ker(d1) with Z^(E-V+1).
The columns of the projected d2 generate boundaries in this cycle lattice.
Smith normal form determines the torsion invariants; comparing the SNF
invariants before and after adjoining the difference cycle tests exact
membership in the boundary lattice.
"""
from collections import defaultdict, deque
import json
from pathlib import Path
import sys

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import borromean_semisimplicial_core as core
import borromean_semisimplicial_dual_core_access_paths as dual
import borromean_semisimplicial_dual_path_homology as stage315

TARGET = (3, 1)
BLOCKED = frozenset((0, 3))
OUTPUT = ROOT / "certificados/borromean_stage316_integral_H1_difference_loop.json"


def smith_invariants(matrix):
    diagonal = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(diagonal[i, i])) for i in range(min(diagonal.rows, diagonal.cols))
            if diagonal[i, i] != 0]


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

    # A deterministic spanning tree of the connected 1-skeleton.
    vertices = simplices[0]
    base = vertices[0]
    parent = {base: None}
    tree_edges = set()
    queue = deque([base])
    while queue:
        vertex = queue.popleft()
        for neighbor, edge in sorted(adjacency_1[vertex], key=lambda item: (repr(item[0]), repr(item[1]))):
            if neighbor not in parent:
                parent[neighbor] = vertex
                tree_edges.add(edge)
                queue.append(neighbor)
    assert len(parent) == len(vertices) == 128
    assert len(tree_edges) == 127

    non_tree_edges = [edge for edge in simplices[1] if edge not in tree_edges]
    assert len(non_tree_edges) == 673
    row_index = {edge: i for i, edge in enumerate(non_tree_edges)}
    triangle_index = {face: i for i, face in enumerate(simplices[2])}

    # Build the two access paths exactly as in Stage 315.
    adjacency, paired = dual.build_dual_graph()
    direct_tets, direct_faces = dual.shortest_dual_path(adjacency, 0, TARGET[0])
    alt_tets, alt_faces = stage315.alternate_path(adjacency, 0, TARGET[0], BLOCKED)
    direct = stage315.path_chain(direct_tets, direct_faces, root_of)
    alternate = stage315.path_chain(alt_tets, alt_faces, root_of)
    difference = defaultdict(int)
    for edge, coefficient in direct.items():
        difference[edge] += coefficient
    for edge, coefficient in alternate.items():
        difference[edge] -= coefficient
    difference = {edge: coefficient for edge, coefficient in difference.items() if coefficient}

    boundary = stage315.chain_boundary(difference, edge_data)
    assert boundary == {}, "The difference 1-chain is not closed."

    # Projection to non-tree edge coordinates is an integral isomorphism
    # from ker(d1) to Z^673.
    projected_d2 = Matrix.zeros(len(non_tree_edges), len(simplices[2]))
    for face, face_boundary in boundaries[2].items():
        col = triangle_index[face]
        for edge, coefficient in face_boundary.items():
            if edge in row_index:
                projected_d2[row_index[edge], col] = int(coefficient)

    cycle_vector = Matrix.zeros(len(non_tree_edges), 1)
    for edge, coefficient in difference.items():
        if edge in row_index:
            cycle_vector[row_index[edge], 0] = int(coefficient)

    # Verify d1*d2=0 independently at the chain level.
    for face, face_boundary in boundaries[2].items():
        composite = defaultdict(int)
        for edge, coefficient in face_boundary.items():
            source, target = edge_data[edge]
            composite[source] -= coefficient
            composite[target] += coefficient
        assert all(value == 0 for value in composite.values())

    # Integral SNF gives H1 = Z^673 / im(projected_d2).
    diagonal = smith_invariants(projected_d2)
    rank = len(diagonal)
    torsion = [value for value in diagonal if value > 1]
    free_rank = len(non_tree_edges) - rank

    # Adjoining c enlarges the boundary lattice by at most one generator.
    # Equality of Smith invariant factors (with unchanged rank) is equivalent
    # to c already belonging to the original full-rank-in-its-span lattice.
    augmented = projected_d2.row_join(cycle_vector)
    augmented_diagonal = smith_invariants(augmented)
    cycle_in_boundary_lattice = (
        len(augmented_diagonal) == len(diagonal)
        and augmented_diagonal == diagonal
    )

    if cycle_in_boundary_lattice:
        class_status = "ZERO_IN_H1"
    elif len(augmented_diagonal) > len(diagonal):
        class_status = "NONZERO_FREE_PART_IN_H1"
    else:
        class_status = "NONZERO_TORSION_OR_LATTICE_INDEX_CHANGE_IN_H1"

    payload = {
        "stage": 316,
        "status": "integral_H1_and_difference_cycle_membership_computed",
        "chain_groups": {"C0": 128, "C1": 800, "C2": 1248, "C3": 576},
        "spanning_tree": {
            "base_vertex": repr(base),
            "tree_edges": len(tree_edges),
            "non_tree_edges": len(non_tree_edges),
            "projection": "ker(d1) -> Z^673 by non-tree edge coefficients"
        },
        "integral_H1": {
            "rank_d2_projected": rank,
            "free_rank": free_rank,
            "torsion_invariant_factors": torsion,
            "all_nonzero_smith_factors": diagonal
        },
        "difference_cycle": {
            "closed": True,
            "support_edges": len(difference),
            "projected_non_tree_support": sum(1 for e in difference if e in row_index),
            "class_status": class_status,
            "boundary_lattice_snf": diagonal,
            "boundary_lattice_plus_cycle_snf": augmented_diagonal
        },
        "interpretation": (
            "A nonzero H1 class proves the loop is nontrivial in pi1."
            if class_status != "ZERO_IN_H1"
            else "The loop is zero in H1; this does not prove it is null-homotopic in pi1."
        ),
        "limitations": [
            "The result is relative to the finite semisimplicial compact-core model.",
            "A zero H1 class does not settle triviality in the nonabelian fundamental group.",
            "No marked identification with a Wirtinger meridian is asserted."
        ],
        "verifier": "scripts/borromean_semisimplicial_dual_path_integral_homology.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Projected d2 shape:", projected_d2.shape)
    print("Integral H1 free rank:", free_rank)
    print("Integral H1 torsion factors:", torsion)
    print("Difference cycle closed: PASS")
    print("Difference cycle class:", class_status)


if __name__ == "__main__":
    main()
