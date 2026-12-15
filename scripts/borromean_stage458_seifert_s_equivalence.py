#!/usr/bin/env python3
"""Stage 458: exact determinant checks for Seifert S-equivalence moves."""
import itertools
import json
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
t = sp.symbols("t")
a, b, c, d, u, v, k = sp.symbols("a b c d u v k")


def enlargement_type_one(A, eta):
    n = A.rows
    zero_col = sp.zeros(n, 1)
    top = A.row_join(zero_col).row_join(zero_col)
    middle = eta.T.row_join(sp.zeros(1, 2))
    bottom = sp.zeros(1, n).row_join(sp.Matrix([[1, 0]]))
    return sp.Matrix.vstack(top, middle, bottom)


def enlargement_type_two(A, xi):
    n = A.rows
    top = A.row_join(xi).row_join(sp.zeros(n, 1))
    middle = sp.zeros(1, n).row_join(sp.Matrix([[0, 1]]))
    bottom = sp.zeros(1, n + 2)
    return sp.Matrix.vstack(top, middle, bottom)


def alexander_det(M):
    return sp.factor((M - t * M.T).det())


def main():
    A = sp.Matrix([[a, b], [c, d]])
    eta = sp.Matrix([u, v])
    xi = sp.Matrix([u, v])
    base = alexander_det(A)

    B1 = enlargement_type_one(A, eta)
    B2 = enlargement_type_two(A, xi)
    det1 = alexander_det(B1)
    det2 = alexander_det(B2)
    enlargement_one_ok = sp.factor(det1 - t * base) == 0
    enlargement_two_ok = sp.factor(det2 - t * base) == 0

    # Basis changes are congruences P^T A P with P unimodular.
    # Verify representative generators: elementary shear and swap.
    P_shear = sp.Matrix([[1, k], [0, 1]])
    P_swap = sp.Matrix([[0, 1], [1, 0]])
    shear_det = alexander_det(P_shear.T * A * P_shear)
    swap_det = alexander_det(P_swap.T * A * P_swap)
    shear_ok = sp.factor(shear_det - base) == 0
    swap_ok = sp.factor(swap_det - base) == 0

    # The trefoil example from Stage 457: one enlargement changes
    # the determinant only by the Laurent unit t.
    V = sp.Matrix([[1, 0], [-1, 1]])
    trefoil = alexander_det(V)
    enlarged_trefoil = alexander_det(enlargement_type_one(V, sp.Matrix([2, -3])))
    trefoil_ok = sp.factor(trefoil - (t**2 - t + 1)) == 0
    trefoil_enlargement_ok = sp.factor(enlarged_trefoil - t * trefoil) == 0

    checks = {
        "first_elementary_enlargement_multiplies_by_t": enlargement_one_ok,
        "second_elementary_enlargement_multiplies_by_t": enlargement_two_ok,
        "unimodular_shear_congruence_preserves_determinant": shear_ok,
        "basis_swap_congruence_preserves_determinant": swap_ok,
        "trefoil_stage457_polynomial_reproduced": trefoil_ok,
        "trefoil_stabilization_changes_only_by_unit_t": trefoil_enlargement_ok,
    }
    assert all(checks.values()), checks

    payload = {
        "stage": 458,
        "status": "exact_symbolic_checks_passed",
        "generic_2x2_matrix": [[str(A[i, j]) for j in range(2)] for i in range(2)],
        "base_determinant": str(base),
        "first_enlargement_determinant": str(det1),
        "second_enlargement_determinant": str(det2),
        "basis_change_examples": {
            "shear_matrix": [[1, "k"], [0, 1]],
            "swap_matrix": [[0, 1], [1, 0]]
        },
        "trefoil_polynomial": str(trefoil),
        "trefoil_enlarged_polynomial": str(enlarged_trefoil),
        "checks": checks,
        "limitations": [
            "The script verifies symbolic determinant identities for a generic 2x2 block and representative unimodular basis changes.",
            "The general congruence identity follows from det(P^T C P)=det(P)^2 det(C) and det(P)=±1.",
            "The geometric theorem that Seifert surfaces are related by isotopy and arc surgeries is cited, not reproved computationally.",
            "The calculation establishes invariance of the Alexander determinant under S-equivalence; it does not classify knots."
        ],
        "verifier": "scripts/borromean_stage458_seifert_s_equivalence.py"
    }
    target = ROOT / "certificados/borromean_stage458_seifert_s_equivalence.json"
    target.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
    print("Stage 458: PASS")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
