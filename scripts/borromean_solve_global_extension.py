#!/usr/bin/env python3
"""Solve the fixed-boundary cocycle extension system over Q, then test Z.

Requires SymPy:
    python -m pip install sympy
Run after borromean_global_extension_system.py.
"""
import json
from sympy import Matrix, SparseMatrix, Rational, lcm


def main():
    with open("borromean_global_extension_system.json", encoding="utf-8") as stream:
        system = json.load(stream)
    m = system["equation_count"]
    n = system["unknown_edge_count"]
    entries = {}
    rhs = []
    for i, equation in enumerate(system["equations"]):
        rhs.append(int(equation["rhs"]))
        for j, value in equation["coefficients"].items():
            entries[(i, int(j))] = int(value)

    A = SparseMatrix(m, n, entries)
    b = Matrix(rhs)
    print(f"Loaded exact system: {m} x {n}; nnz={len(entries)}")
    solution, parameters = A.gauss_jordan_solve(b)
    print("Rational consistency: PASS")
    print("Free parameters:", len(parameters))

    # Setting free parameters to zero gives a canonical rational solution.
    if parameters.rows:
        solution = solution.subs({p: 0 for p in parameters})

    denominators = [int(value.q) for value in solution]
    common_denominator = 1
    for denominator in denominators:
        common_denominator = lcm(common_denominator, denominator)
    print("Canonical rational solution denominator:", common_denominator)

    if common_denominator == 1:
        integer_solution = [int(value) for value in solution]
        residual = A * Matrix(integer_solution) - b
        assert all(value == 0 for value in residual)
        print("Integral solution: PASS")
        result = {
            "coefficient_ring": "Z",
            "boundary_values_fixed": True,
            "boundary_edge_values": system["boundary_edge_values"],
            "free_edge_roots": system["free_edge_roots"],
            "free_edge_values": integer_solution,
            "equation_count": m,
            "unknown_count": n,
            "verified_residual_max": 0,
        }
        with open("borromean_global_extension_solution.json", "w", encoding="utf-8") as stream:
            json.dump(result, stream, indent=2)
        print("INTEGER_SOLUTION_JSON=" + json.dumps(result, separators=(",", ":")))
        print("Exported: borromean_global_extension_solution.json")
    else:
        print("Chosen rational solution is not integral.")
        print("This does NOT prove that no integral solution exists;")
        print("an integer-kernel/Smith-normal-form search is still required.")


if __name__ == "__main__":
    main()
