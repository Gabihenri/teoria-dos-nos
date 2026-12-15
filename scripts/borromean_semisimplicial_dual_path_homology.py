#!/usr/bin/env python3
"""Stage 315: detect the homology class of the Stage 314 path-difference loop.

This verifier is included in the main Python workflow.

A global integral 1-cocycle is reconstructed from the Stage 279 certificate.
Its value on the closed edge chain p_direct - p_alternate is a homotopy
invariant. A nonzero value proves the loop nontrivial in H_1 and hence in pi_1.
A zero value is inconclusive; it does not prove null-homotopy.
"""
from collections import defaultdict, deque
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import borromean_semisimplicial_core as core
import borromean_strand_cusp_edge_orbits as cusp
import borromean_semisimplicial_dual_core_access_paths as dual

TARGET = (3, 1)
BLOCKED = frozenset((0, 3))
COCHAIN_FILE = ROOT / "certificados/borromean_global_extension_solution.json"
OUTPUT = ROOT / "certificados/borromean_stage315_difference_loop_homology.json"


def alternate_path(adjacency, start, target, blocked):
    parent = {start: None}
    parent_edge = {}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        if u == target:
            break
        for v, edge in sorted(adjacency[u], key=lambda z: (z[0], z[1]["source_hexagon"])):
            if frozenset((u, v)) == blocked or v in parent:
                continue
            parent[v] = u
            parent_edge[v] = edge
            queue.append(v)
    assert target in parent
    vertices, edges = [], []
    v = target
    while v is not None:
        vertices.append(v)
        if parent[v] is not None:
            edges.append(parent_edge[v])
        v = parent[v]
    return list(reversed(vertices)), list(reversed(edges))


def local_steps(tetrahedra, face_edges):
    steps = []
    quotient_vertices = [(tetrahedra[0], "P")]
    for edge in face_edges:
        source_poly = (edge["source_tetrahedron"], "P")
        source_hex = (edge["source_tetrahedron"], "H", edge["source_hexagon"])
        target_hex = (edge["target_tetrahedron"], "H", edge["target_hexagon"])
        target_poly = (edge["target_tetrahedron"], "P")
        steps.append((source_poly, source_hex))
        quotient_vertices.append(source_hex)
        quotient_vertices.append(target_poly)
        steps.append((target_hex, target_poly))
    steps.append(((tetrahedra[-1], "P"), (TARGET[0], "T", TARGET[1])))
    quotient_vertices.append((TARGET[0], "T", TARGET[1]))
    return steps, quotient_vertices


def dim(cell):
    return 3 if cell[1] == "P" else 2


def edge_key(a, b):
    return (a, b) if dim(a) < dim(b) else (b, a)


def path_chain(tetrahedra, face_edges, root_of):
    steps, quotient_vertices = local_steps(tetrahedra, face_edges)
    assert len(steps) + 1 == len(quotient_vertices)
    chain = defaultdict(int)
    for i, (a, b) in enumerate(steps):
        edge = root_of[edge_key(a, b)]
        # Canonical barycentric edge orientation is low-dimensional -> high-dimensional.
        sign = 1 if dim(a) < dim(b) else -1
        chain[edge] += sign
    return {e: c for e, c in chain.items() if c}


def chain_boundary(chain, edge_data):
    boundary = defaultdict(int)
    for edge, coefficient in chain.items():
        source, target = edge_data[edge]
        boundary[source] -= coefficient
        boundary[target] += coefficient
    return {v: c for v, c in boundary.items() if c}


def evaluate(cochain, chain):
    return sum(cochain[edge] * coefficient for edge, coefficient in chain.items())


def main():
    data = json.loads(COCHAIN_FILE.read_text(encoding="utf-8"))
    cochain = {int(k): int(v) for k, v in data["boundary_edge_values"].items()}
    cochain.update({
        int(edge): int(value)
        for edge, value in zip(data["free_edge_roots"], data["free_edge_values"])
    })
    assert len(cochain) == 800

    cells, closure = core.build_local_face_posets()
    flags = core.all_local_flags(cells, closure)
    groups, root_of = core.quotient_flags(flags)
    simplices, boundaries = core.boundary_matrices(groups, root_of)
    assert tuple(len(simplices[d]) for d in range(4)) == (128, 800, 1248, 576)
    assert set(cochain) == set(simplices[1])

    # Independently verify delta U = 0 on every 2-simplex.
    face_residuals = {
        face: sum(coefficient * cochain[edge]
                  for edge, coefficient in boundary.items())
        for face, boundary in boundaries[2].items()
    }
    assert all(value == 0 for value in face_residuals.values())

    edge_data = {}
    for edge in simplices[1]:
        representative = groups[edge][0]
        source = root_of[(representative[0],)]
        target = root_of[(representative[1],)]
        for occurrence in groups[edge]:
            assert root_of[(occurrence[0],)] == source
            assert root_of[(occurrence[1],)] == target
        edge_data[edge] = (source, target)

    adjacency, paired = dual.build_dual_graph()
    direct_tets, direct_faces = dual.shortest_dual_path(adjacency, 0, TARGET[0])
    alt_tets, alt_faces = alternate_path(adjacency, 0, TARGET[0], BLOCKED)
    assert direct_tets[0] == alt_tets[0] == 0
    assert direct_tets[-1] == alt_tets[-1] == TARGET[0]
    assert direct_tets != alt_tets

    direct = path_chain(direct_tets, direct_faces, root_of)
    alternate = path_chain(alt_tets, alt_faces, root_of)
    difference = defaultdict(int)
    for edge, coefficient in direct.items():
        difference[edge] += coefficient
    for edge, coefficient in alternate.items():
        difference[edge] -= coefficient
    difference = {e: c for e, c in difference.items() if c}

    direct_boundary = chain_boundary(direct, edge_data)
    alternate_boundary = chain_boundary(alternate, edge_data)
    difference_boundary = chain_boundary(difference, edge_data)
    assert direct_boundary == alternate_boundary
    assert difference_boundary == {}

    direct_value = evaluate(cochain, direct)
    alternate_value = evaluate(cochain, alternate)
    difference_value = evaluate(cochain, difference)
    assert difference_value == direct_value - alternate_value

    if difference_value:
        conclusion = "NONTRIVIAL_IN_H1_AND_PI1"
    else:
        conclusion = "HOMOLOGY_TEST_INCONCLUSIVE"

    payload = {
        "stage": 315,
        "status": "global_cocycle_evaluation_on_dual_path_difference",
        "cochain_source": "certificados/borromean_global_extension_solution.json",
        "checks": {
            "global_edge_values": len(cochain),
            "two_simplex_cocycle_equations": len(face_residuals),
            "all_cocycle_residuals_zero": True,
            "direct_and_alternate_paths_have_same_boundary": True,
            "difference_chain_is_closed": True
        },
        "paths": {
            "direct_tetrahedra": direct_tets,
            "alternate_tetrahedra": alt_tets,
            "direct_edge_chain_support": len(direct),
            "alternate_edge_chain_support": len(alternate)
        },
        "cohomology_pairing": {
            "direct_path_value": direct_value,
            "alternate_path_value": alternate_value,
            "difference_loop_value": difference_value,
            "interpretation": "Evaluation of an integral cocycle on the closed difference cycle."
        },
        "conclusion": conclusion,
        "limitations": [
            "A nonzero pairing proves the difference loop is nontrivial in H1 and therefore in pi1.",
            "A zero pairing does not prove the loop is null-homotopic; other cohomology classes or nonabelian invariants may detect it.",
            "This calculation does not identify the strand cusp with a named Wirtinger meridian."
        ],
        "verifier": "scripts/borromean_semisimplicial_dual_path_homology.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Global cocycle equations:", len(face_residuals), "PASS")
    print("Difference chain closed: PASS")
    print("Direct / alternate cocycle evaluations:", direct_value, alternate_value)
    print("Difference-loop pairing:", difference_value)
    print("Conclusion:", conclusion)


if __name__ == "__main__":
    main()
