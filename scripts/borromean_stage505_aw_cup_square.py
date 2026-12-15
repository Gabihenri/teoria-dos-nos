#!/usr/bin/env python3
"""Stage 505: Alexander-Whitney square of the certified global meridian cocycle.

This is a cochain-level computation on the compact semisimplicial model.
It does not identify three independent meridian cocycles and does not compute
the triple Massey product.
"""
from collections import Counter, defaultdict
from pathlib import Path
import hashlib
import json
import runpy

from sympy import Matrix, SparseMatrix, lcm

ROOT = Path(__file__).resolve().parents[1]
CORE = runpy.run_path(str(ROOT / "scripts/borromean_semisimplicial_core.py"))


def build_model():
    cells, closure = CORE["build_local_face_posets"]()
    flags = CORE["all_local_flags"](cells, closure)
    groups, root_of = CORE["quotient_flags"](flags)
    simplices, boundaries = CORE["boundary_matrices"](groups, root_of)
    return groups, root_of, simplices, boundaries


def main():
    groups, root_of, simplices, boundaries = build_model()
    assert {d: len(simplices[d]) for d in range(4)} == {
        0: 128, 1: 800, 2: 1248, 3: 576
    }

    cert = json.loads(
        (ROOT / "certificados/borromean_global_extension_solution.json")
        .read_text(encoding="utf-8")
    )
    U = {int(k): int(v) for k, v in cert["boundary_edge_values"].items()}
    U.update({
        int(root): int(value)
        for root, value in zip(cert["free_edge_roots"], cert["free_edge_values"])
    })
    assert len(U) == 800 and set(U) == set(simplices[1])

    # Independent direct check that U is a cocycle on every 2-simplex.
    for face in simplices[2]:
        assert sum(c * U[e] for e, c in boundaries[2][face].items()) == 0

    # Alexander-Whitney: (u cup v)[[v0,v1,v2]] = u([v0,v1])v([v1,v2]).
    cup_square = {}
    for triangle in simplices[2]:
        representative = groups[triangle][0]
        front = root_of[representative[:2]]
        back = root_of[representative[1:]]
        cup_square[triangle] = U[front] * U[back]

    # The cup square must be closed. Recompute its coboundary on all 576 3-simplices.
    delta_cup = {}
    for tetra in simplices[3]:
        value = sum(
            coefficient * cup_square[face]
            for face, coefficient in boundaries[3][tetra].items()
        )
        if value:
            delta_cup[tetra] = value
    assert not delta_cup, delta_cup

    # Solve dP = U cup U over Q using the exact integral coboundary matrix.
    edge_roots = simplices[1]
    face_roots = simplices[2]
    edge_index = {root: i for i, root in enumerate(edge_roots)}
    face_index = {root: i for i, root in enumerate(face_roots)}
    entries = {}
    for face in face_roots:
        row = face_index[face]
        for edge, coefficient in boundaries[2][face].items():
            entries[(row, edge_index[edge])] = int(coefficient)
    A = SparseMatrix(len(face_roots), len(edge_roots), entries)
    b = Matrix([int(cup_square[face]) for face in face_roots])
    solution, parameters = A.gauss_jordan_solve(b)
    if parameters.rows:
        solution = solution.subs({parameter: 0 for parameter in parameters})

    denominator = 1
    for value in solution:
        denominator = lcm(denominator, int(value.q))
    residual = A * solution - b
    assert all(value == 0 for value in residual)

    primitive = [str(value) for value in solution]
    integral_primitive = denominator == 1
    if integral_primitive:
        assert all(value.q == 1 for value in solution)

    sparse_cup = {
        str(root): int(value)
        for root, value in cup_square.items() if value
    }
    cup_json = json.dumps(sparse_cup, sort_keys=True, separators=(",", ":"))
    payload = {
        "stage": 505,
        "status": (
            "integral_cup_square_primitive_verified"
            if integral_primitive else "rational_cup_square_primitive_verified"
        ),
        "model": {
            "simplex_counts": {"vertices": 128, "edges": 800, "triangles": 1248, "tetrahedra": 576},
            "cochain_source": "certificados/borromean_global_extension_solution.json",
            "cochain_coefficients": 800
        },
        "operation": "Alexander-Whitney cup square U cup U",
        "checks": {
            "input_cochain_is_closed": True,
            "cup_square_is_closed_on_all_3_simplices": True,
            "exact_linear_system_solved": True,
            "primitive_residual_is_identically_zero": True,
            "primitive_is_integral": integral_primitive
        },
        "cup_square": {
            "nonzero_coefficients": len(sparse_cup),
            "sha256_sparse_coefficients": hashlib.sha256(cup_json.encode("utf-8")).hexdigest()
        },
        "primitive": {
            "coefficient_count": len(primitive),
            "common_denominator": int(denominator),
            "coefficients": primitive
        },
        "limitations": [
            "Only one certified global meridian cocycle (the strand-cusp class) is used.",
            "This computes its self cup product, not mixed products of three independently identified meridian classes.",
            "The calculation does not construct the defining system or the triple Massey representative.",
            "At Stage 505 the named component was unresolved; Stage 433 later identifies the strand cusp boundary as the homology line -m1, while its fully oriented based peripheral marking remains open.",
            "A rational primitive, if the canonical free-parameter choice is nonintegral, is not by itself an integral defining cochain."
        ],
        "verifier": "scripts/borromean_stage505_aw_cup_square.py"
    }
    output = ROOT / "certificados/borromean_stage505_aw_cup_square.json"
    output.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print("Global meridian cocycle: PASS (800 edge coefficients)")
    print("Alexander-Whitney cup square: PASS")
    print("Cup square closed on all 576 tetrahedra: PASS")
    print("Exact primitive residual: PASS")
    print("Primitive denominator:", denominator)
    print("Integral primitive:", integral_primitive)
    print("Stage 505: PASS (cochain-level square audit)")


if __name__ == "__main__":
    main()
