#!/usr/bin/env python3
"""Stage 347: exact integral computation of H^1(C3, K_ab).

Uses the certified Stage 342 Reidemeister-Schreier presentation/action and
requires the successful Stage 346 relator-preservation certificate.
Computes the Smith normal form of K_ab, the induced action on its free
quotient, and the integral lattice quotient ker(1+T+T^2)/im(T-1).
"""
import json
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_decomp, smith_normal_form
from sympy.polys.domains import ZZ

ROOT = Path(__file__).resolve().parents[1]
KFILE = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"
C346 = ROOT / "certificados/borromean_stage346_schreier_action_relator_certificates.json"
OUT = ROOT / "certificados/borromean_stage347_integral_H1_kernel_abelianization.json"


def word_vector(word, names):
    v = sp.zeros(1, len(names))
    for name, exponent in word:
        v[0, names.index(name)] += int(exponent)
    return v


def matrix_json(matrix):
    return [[int(matrix[i, j]) for j in range(matrix.cols)]
            for i in range(matrix.rows)]


def diagonal_nonzero(matrix):
    return [int(matrix[i, i]) for i in range(min(matrix.rows, matrix.cols))
            if matrix[i, i] != 0]


def in_relation_lattice(U, diagonal, vector):
    """Test vector in columns of relation matrix via Smith coordinates."""
    y = U * vector
    for i, d in enumerate(diagonal):
        if int(y[i, 0]) % int(d) != 0:
            return False
    return all(int(y[i, 0]) == 0 for i in range(len(diagonal), U.rows))


def main():
    kd = json.loads(KFILE.read_text(encoding="utf-8"))
    c346 = json.loads(C346.read_text(encoding="utf-8"))
    assert c346["status"] == (
        "all_eight_schreier_relator_images_have_explicit_normal_closure_certificates"
    )
    assert c346["certified_relator_images"] == 8
    assert c346["checks"]["all_eight_expanded_identities_verified"] is True

    names = list(kd["kernel_presentation"]["generators"])
    relators = kd["kernel_presentation"]["relators"]
    images = kd["induced_sigma"]["generator_images"]
    n = len(names)
    assert n == 9 and len(relators) == 8

    # Exponent-sum relation matrix: columns are relator classes in Z^9.
    Rrows = sp.zeros(len(relators), n)
    for i, rel in enumerate(relators):
        Rrows[i, :] = word_vector(rel, names)
    Rel = Rrows.T

    # Column-action convention: generator basis vector e_i maps to
    # the exponent-sum column of sigma(s_i).
    A = sp.zeros(n, n)
    for i, name in enumerate(names):
        A[:, i] = word_vector(images[name], names).T

    Drel, Urel, Vrel = smith_normal_decomp(Rel, domain=ZZ)
    diag = diagonal_nonzero(Drel)
    rank_rel = len(diag)
    assert diag == [1, 1, 2]
    assert rank_rel == 3
    assert Urel * Rel * Vrel == Drel

    # Verify the induced map respects the integral relation lattice.
    for j in range(Rel.cols):
        assert in_relation_lattice(Urel, diag, A * Rel[:, j])

    # Verify sigma^3 acts trivially on the abelianized quotient.
    for j in range(n):
        assert in_relation_lattice(Urel, diag, (A**3 - sp.eye(n))[:, j])

    # In Smith coordinates the abelianization is Z/1 + Z/1 + Z/2 + Z^6.
    # The torsion subgroup is the Z/2 summand.  Its positive-degree
    # C3-cohomology vanishes because multiplication by 3 is invertible on it.
    T = Urel * A * Urel.inv()
    assert T[3:9, 0:3] == sp.zeros(6, 3)
    F = T[3:9, 3:9]
    assert F**3 == sp.eye(6)

    # Compute H^1(C3,Z^6) = ker(N)/im(F-I) as an exact lattice quotient.
    N = sp.eye(6) + F + F**2
    delta = F - sp.eye(6)
    assert N * delta == sp.zeros(6, 6)
    Dn, Un, Vn = smith_normal_decomp(N, domain=ZZ)
    rank_N = len(diagonal_nonzero(Dn))
    assert rank_N == 2
    assert Un * N * Vn == Dn

    # The last four columns of Vn are an integral basis of ker(N).
    Vn_inv = Vn.inv()
    coordinates = Vn_inv * delta
    assert coordinates[:rank_N, :] == sp.zeros(rank_N, 6)
    C = coordinates[rank_N:, :]
    assert C.shape == (4, 6)
    DC = smith_normal_form(C, domain=ZZ)
    assert diagonal_nonzero(DC) == [1, 1, 1, 1]

    payload = {
        "stage": 347,
        "status": "H1_C3_of_integral_kernel_abelianization_is_trivial",
        "input": {
            "kernel_generators": n,
            "kernel_relators": len(relators),
            "stage346_relator_certificates": c346["certified_relator_images"]
        },
        "abelianization": {
            "smith_diagonal_nonzero": diag,
            "free_rank": 6,
            "torsion_invariants": [2],
            "smith_left_transform": matrix_json(Urel),
            "induced_action_in_smith_coordinates": matrix_json(T),
            "free_quotient_action": matrix_json(F),
            "free_quotient_action_order_divides_three": True
        },
        "cohomology_calculation": {
            "norm_matrix": matrix_json(N),
            "norm_smith_diagonal_nonzero": diagonal_nonzero(Dn),
            "norm_kernel_rank": 4,
            "kernel_basis_change": matrix_json(Vn),
            "coboundary_coordinates_in_norm_kernel": matrix_json(C),
            "coboundary_smith_diagonal_nonzero": diagonal_nonzero(DC),
            "free_part_H1": "0",
            "torsion_part": "H^q(C3,Z/2)=0 for q>0 since 3 is invertible on Z/2",
            "integral_H1": "0"
        },
        "checks": {
            "abelianization_smith_decomposition_verified": True,
            "action_preserves_relation_lattice": True,
            "sigma_cubed_identity_on_abelianization": True,
            "norm_times_coboundary_is_zero": True,
            "integer_kernel_basis_verified_by_smith_decomposition": True,
            "coboundary_lattice_is_saturated_in_norm_kernel": True
        },
        "consequence": [
            "Every nonabelian cocycle class in H^1(C3,K) maps to the trivial class in H^1(C3,K_ab).",
            "Consequently every class admits a representative in the commutator subgroup [K,K], after twisted conjugation by a lift of an abelianized coboundary.",
            "This is a reduction of the nonabelian classification problem, not a proof that H^1(C3,K) is trivial."
        ],
        "scope_limits": [
            "The computation classifies only the induced action on the abelianization K_ab.",
            "No conclusion is drawn about H^1(C3,[K,K]) or H^1(C3,K).",
            "No count of conjugacy classes of order-three subgroups or singular link components is established."
        ],
        "verifier": "scripts/borromean_stage347_integral_H1_kernel_abelianization.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("K_ab = Z^6 + Z/2")
    print("H^1(C3, K_ab) = 0, verified by exact Smith normal forms")
    print("Nonabelian classes reduce to representatives in [K,K].")


if __name__ == "__main__":
    main()
