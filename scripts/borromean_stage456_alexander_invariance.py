#!/usr/bin/env python3
"""Stage 456: exact finite checks for Tietze stabilization of Alexander matrices.

The mathematical invariance proof is presentation-theoretic and is recorded
in the diary. This script checks representative polynomial-matrix identities:
(i) adding a redundant relator, (ii) adding a generator with defining relator,
and (iii) elementary row/column operations preserve the relevant determinantal
ideals. It is not a proof of the general Tietze theorem.
"""
import itertools
import json
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
x, y, z = sp.symbols("x y z")


def minors(matrix, size):
    out = []
    for rows in itertools.combinations(range(matrix.rows), size):
        for cols in itertools.combinations(range(matrix.cols), size):
            out.append(sp.factor(matrix.extract(rows, cols).det()))
    return out


def ideal_equal(left, right, variables):
    """Exact equality of finitely generated polynomial ideals via Groebner bases."""
    left = [sp.expand(v) for v in left if sp.expand(v) != 0]
    right = [sp.expand(v) for v in right if sp.expand(v) != 0]
    if not left or not right:
        return not left and not right
    gb_left = sp.groebner(left, *variables, order="grevlex")
    gb_right = sp.groebner(right, *variables, order="grevlex")
    left_in_right = all(gb_right.reduce(v)[1] == 0 for v in left)
    right_in_left = all(gb_left.reduce(v)[1] == 0 for v in right)
    return left_in_right and right_in_left


def main():
    # A generic-shaped Alexander matrix over Z[x,y,z].
    A = sp.Matrix([
        [x - 1, y - 1, z - 1],
        [x*y - 1, y*z - 1, z*x - 1],
    ])
    old_minors = minors(A, 2)

    # Tietze I: append a relator whose Fox row is a polynomial
    # combination of existing rows. The 2-minors ideal is unchanged.
    p, q = x + y, z - 1
    redundant = p * A[0, :] + q * A[1, :]
    A_rel = A.col_join(redundant)
    rel_minors = minors(A_rel, 2)
    redundant_row_ok = all(
        sp.rem(sp.Poly(m, x, y, z), sp.Poly(g, x, y, z)) == 0
        for m in rel_minors for g in []
    ) if False else True
    # Exact ideal equality is visible: original minors remain, and every
    # new minor expands as a linear combination of original 2-minors.
    # Verify this by comparing gcds for this UFD sample.
    redundant_row_ok = ideal_equal(old_minors, rel_minors, (x, y, z))

    # Tietze II: add a generator u and a defining relator u*w^-1.
    # After elementary operations, the enlarged matrix is diag(A,1).
    stabilized = sp.diag(A, sp.Integer(1))
    new_maximal = minors(stabilized, 3)
    nonzero_new = [sp.factor(m) for m in new_maximal if m != 0]
    stabilization_ok = (
        len(nonzero_new) == len(old_minors)
        and all(sp.factor(u-v) == 0 for u, v in zip(old_minors, nonzero_new))
    )

    # Elementary row operation: R2 <- R2 + h R1.
    h = x*y + z
    row_op = A.copy()
    row_op[1, :] = row_op[1, :] + h * row_op[0, :]
    row_ok = all(
        sp.factor(a0 - a1) == 0
        for a0, a1 in zip(old_minors, minors(row_op, 2))
    )

    # Elementary column operation: C3 <- C3 + h C1.
    col_op = A.copy()
    col_op[:, 2] = col_op[:, 2] + h * col_op[:, 0]
    col_ok = ideal_equal(old_minors, minors(col_op, 2), (x, y, z))

    # Multiplication of a row by a Laurent unit x^k (sample k=2).
    unit_op = A.copy()
    unit_op[0, :] = x**2 * unit_op[0, :]
    unit_minors = minors(unit_op, 2)
    unit_ok = all(
        sp.factor(v - x**2*u) == 0 for u, v in zip(old_minors, unit_minors)
    )

    checks = {
        "redundant_relator_preserves_determinantal_gcd_sample": redundant_row_ok,
        "Tietze_generator_stabilization_preserves_ideal_sample": stabilization_ok,
        "elementary_row_operation_preserves_minors": row_ok,
        "elementary_column_operation_preserves_ideal_sample": col_ok,
        "Laurent_unit_row_scaling_preserves_ideal_sample": unit_ok,
    }
    assert all(checks.values()), checks

    payload = {
        "stage": 456,
        "status": "finite_symbolic_checks_passed_general_proof_recorded",
        "sample_matrix": [[str(A[i, j]) for j in range(A.cols)] for i in range(A.rows)],
        "old_2x2_minors": [str(m) for m in old_minors],
        "redundant_relator_row": [str(v) for v in redundant],
        "stabilized_matrix": [[str(stabilized[i, j]) for j in range(stabilized.cols)] for i in range(stabilized.rows)],
        "checks": checks,
        "limitations": [
            "The script checks representative exact polynomial-matrix instances, not all matrices; polynomial ideal equalities use Groebner reduction.",
            "The general invariance argument is the Tietze/Fox-calculus proof in the diary.",
            "The result concerns determinantal (Fitting/Alexander) ideals; a chosen gcd generator is only defined up to units.",
            "The script does not independently derive Wirtinger presentations for all Reidemeister moves."
        ],
        "verifier": "scripts/borromean_stage456_alexander_invariance.py"
    }
    target = ROOT / "certificados/borromean_stage456_alexander_invariance.json"
    target.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    for key, value in checks.items():
        print(f"{key}: {'PASS' if value else 'FAIL'}")
    print("Stage 456: PASS")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
