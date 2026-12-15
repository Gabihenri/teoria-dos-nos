#!/usr/bin/env python3
"""Stage 349: characteristic-three H1 of K_ab/3K_ab.

The module is the exact finite quotient K_ab/3K_ab ~= (F_3)^6.
Compute H^1(C3, M) = ker(I+F+F^2)/im(F-I) over F_3 by exact
Gaussian elimination, using the action matrix certified in Stage 347.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage347_integral_H1_kernel_abelianization.json"
OUT = ROOT / "certificados/borromean_stage349_mod3_H1_kernel_abelianization.json"
P = 3


def mmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) % P
             for j in range(len(b[0]))] for i in range(len(a))]


def madd(a, b):
    return [[(x + y) % P for x, y in zip(ar, br)]
            for ar, br in zip(a, b)]


def msub(a, b):
    return [[(x - y) % P for x, y in zip(ar, br)]
            for ar, br in zip(a, b)]


def rank_mod(a):
    a = [[x % P for x in row] for row in a]
    m, n = len(a), len(a[0])
    pivot = 0
    pivots = []
    for col in range(n):
        row = next((r for r in range(pivot, m) if a[r][col] % P), None)
        if row is None:
            continue
        a[pivot], a[row] = a[row], a[pivot]
        inv = pow(a[pivot][col], -1, P)
        a[pivot] = [(x * inv) % P for x in a[pivot]]
        for r in range(m):
            if r != pivot and a[r][col]:
                factor = a[r][col]
                a[r] = [(x - factor * y) % P
                        for x, y in zip(a[r], a[pivot])]
        pivots.append(col)
        pivot += 1
        if pivot == m:
            break
    return pivot, pivots, a


def main():
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    F = data["abelianization"]["free_quotient_action"]
    n = len(F)
    I = [[int(i == j) for j in range(n)] for i in range(n)]
    F = [[x % P for x in row] for row in F]
    D = msub(F, I)
    N = madd(madd(I, F), mmul(F, F))
    rank_D, piv_D, rref_D = rank_mod(D)
    rank_N, piv_N, rref_N = rank_mod(N)
    assert mmul(N, D) == [[0] * n for _ in range(n)]
    assert mmul(D, D) == N  # in characteristic 3, N=(F-I)^2
    assert rank_D + rank_N == n
    h1_dimension = n - rank_N - rank_D
    assert h1_dimension == 0

    payload = {
        "stage": 349,
        "status": "H1_C3_of_Kab_mod_3_is_trivial",
        "module": "K_ab/3K_ab ~= (F_3)^6",
        "prime": P,
        "action_matrix": F,
        "coboundary_matrix_F_minus_I": D,
        "norm_matrix_I_plus_F_plus_F2": N,
        "characteristic_three_identity": "I+F+F^2=(F-I)^2",
        "ranks_over_F3": {
            "rank_coboundary": rank_D,
            "rank_norm": rank_N,
            "dimension_module": n,
            "dimension_H1": h1_dimension
        },
        "checks": {
            "norm_times_coboundary_zero": True,
            "norm_equals_coboundary_squared_in_characteristic_three": True,
            "image_coboundary_equals_kernel_norm_by_dimension": True,
            "finite_field_gaussian_elimination_exact": True
        },
        "interpretation": [
            "The first abelian finite quotient K_ab/3K_ab detects no nontrivial C3-cocycle classes.",
            "Together with Stage 347, the abelianization provides no obstruction in integral or mod-three coefficients.",
            "This does not imply H1(C3,K)=1 and says nothing about nonabelian finite quotients."
        ],
        "scope_limits": [
            "Only the six-dimensional F3-module K_ab/3K_ab is considered.",
            "No nonabelian quotient of K is classified.",
            "No conclusion about H1(C3,K) or singular link components is established."
        ],
        "verifier": "scripts/borromean_stage349_mod3_H1_kernel_abelianization.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\\n", encoding="utf-8")
    print("dim_F3(K_ab/3K_ab) =", n)
    print("rank(F-I) =", rank_D, "; rank(norm) =", rank_N)
    print("dim H^1(C3, K_ab/3K_ab) =", h1_dimension)


if __name__ == "__main__":
    main()
