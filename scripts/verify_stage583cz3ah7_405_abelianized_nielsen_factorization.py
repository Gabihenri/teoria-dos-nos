#!/usr/bin/env python3
"""AH.7.405: factor abelianized basis transitions into elementary matrices."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7405_404", HERE / "verify_stage583cz3ah7_404_abelianized_tree_transitions.py"
)
AH404 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH404)


def _identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def _matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b)))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def _inverse_unimodular(matrix):
    n = len(matrix)
    augmented = [list(map(int, matrix[i])) + _identity(n)[i] for i in range(n)]
    # Exact Gauss-Jordan over Fractions; unimodularity guarantees integral output.
    from fractions import Fraction
    augmented = [[Fraction(x) for x in row] for row in augmented]
    for col in range(n):
        pivot = next((r for r in range(col, n) if augmented[r][col]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        augmented[col], augmented[pivot] = augmented[pivot], augmented[col]
        scale = augmented[col][col]
        augmented[col] = [x / scale for x in augmented[col]]
        for row in range(n):
            if row == col:
                continue
            factor = augmented[row][col]
            if factor:
                augmented[row] = [
                    x - factor * y for x, y in zip(augmented[row], augmented[col])
                ]
    result = [row[n:] for row in augmented]
    if any(x.denominator != 1 for row in result for x in row):
        raise AssertionError("inverse of unimodular integer matrix was not integral")
    return [[int(x) for x in row] for row in result]


def _factor_row_operations(matrix):
    """Reduce U to I using swaps, sign changes and integer row additions."""
    a = [row[:] for row in matrix]
    n = len(a)
    operations = []

    def swap_rows(i, j):
        a[i], a[j] = a[j], a[i]
        operations.append({"kind": "swap", "i": i, "j": j})

    def add_row(target, source, multiple):
        a[target] = [
            x + multiple * y for x, y in zip(a[target], a[source])
        ]
        operations.append({
            "kind": "add", "target": target,
            "source": source, "multiple": multiple
        })

    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col] != 0), None)
        if pivot is None:
            raise ValueError("matrix is singular")
        if pivot != col:
            swap_rows(col, pivot)

        # Euclidean row operations produce gcd(entries in this column) in pivot.
        changed = True
        while changed:
            changed = False
            for row in range(col + 1, n):
                if a[row][col] == 0:
                    continue
                quotient = a[row][col] // a[col][col]
                add_row(row, col, -quotient)
                if a[row][col] != 0:
                    swap_rows(col, row)
                    changed = True
                    break

        if a[col][col] == -1:
            a[col] = [-x for x in a[col]]
            operations.append({"kind": "sign", "i": col})
        elif a[col][col] != 1:
            raise AssertionError(
                f"unimodular pivot should be ±1 after Euclidean reduction, got {a[col][col]}"
            )

        for row in range(n):
            if row == col or a[row][col] == 0:
                continue
            add_row(row, col, -a[row][col])

    if a != _identity(n):
        raise AssertionError(f"row reduction did not reach identity: {a}")
    return operations

def _apply_row_operations(matrix, operations):
    a = [row[:] for row in matrix]
    for op in operations:
        if op["kind"] == "swap":
            i, j = op["i"], op["j"]
            a[i], a[j] = a[j], a[i]
        elif op["kind"] == "sign":
            i = op["i"]
            a[i] = [-x for x in a[i]]
        else:
            i, j, k = op["target"], op["source"], op["multiple"]
            a[i] = [x + k * y for x, y in zip(a[i], a[j])]
    return a


def verify():
    base = AH404.verify()
    trees = base["tree_abelianization_data"]
    transitions = []
    for item in base["adjacent_transition_data"]:
        source_key = str(sorted(AH404.AH402.verify()["maximal_trees"][item["source_tree_index"]]))
        target_key = str(sorted(AH404.AH402.verify()["maximal_trees"][item["target_tree_index"]]))
        source = trees[source_key]["abelianization_matrix_rows"]
        target = trees[target_key]["abelianization_matrix_rows"]
        transition = _matmul(target, _inverse_unimodular(source))
        if abs(AH404._determinant(transition)) != 1:
            raise AssertionError("relative transition matrix is not unimodular")
        operations = _factor_row_operations(transition)
        if _apply_row_operations(transition, operations) != _identity(5):
            raise AssertionError("elementary operations failed to reduce transition")
        transitions.append({
            "source_tree_index": item["source_tree_index"],
            "target_tree_index": item["target_tree_index"],
            "removed_edge": item["removed_edge"],
            "added_edge": item["added_edge"],
            "relative_transition_matrix": transition,
            "determinant": AH404._determinant(transition),
            "elementary_row_operations_reducing_to_identity": operations,
            "factorization_verified": True,
        })
    if len(transitions) != 18:
        raise AssertionError("expected 18 relative transition factorizations")
    return {
        "transition_count": len(transitions),
        "all_relative_matrices_unimodular": True,
        "all_18_factorizations_verified": True,
        "transitions": transitions,
        "scope": (
            "The elementary operations factor only the induced matrices on "
            "abelianization Z^5. They are candidate shadows of Nielsen moves; "
            "they are not yet lifts to free-word substitutions in F5 and do "
            "not prove nonabelian equivalence."
        ),
    }


if __name__ == "__main__":
    print(verify())
