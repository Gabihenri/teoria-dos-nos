#!/usr/bin/env python3
"""Stage 350: all finite cyclic-coefficient reductions of K_ab have H1=0.

Certifies integrally that ker(I+F+F^2)=im(F-I) as primitive lattices.
The exact sequence then splits over Z, so reduction modulo every m preserves
exactness. The Z/2 torsion summand has vanishing positive C3-cohomology.
"""
import json
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_decomp
from sympy.polys.domains import ZZ

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage347_integral_H1_kernel_abelianization.json"
OUT = ROOT / "certificados/borromean_stage350_all_finite_abelian_coefficients.json"


def diag_nonzero(M):
    return [abs(int(M[i, i])) for i in range(min(M.rows, M.cols))
            if M[i, i] != 0]


def jmat(M):
    return [[int(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]


def main():
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    F = sp.Matrix(data["abelianization"]["free_quotient_action"])
    I = sp.eye(F.rows)
    D, N = F - I, I + F + F**2
    assert N * D == sp.zeros(F.rows)
    assert F**3 == I

    SD, UD, VD = smith_normal_decomp(D, domain=ZZ)
    SN, UN, VN = smith_normal_decomp(N, domain=ZZ)
    dD, dN = diag_nonzero(SD), diag_nonzero(SN)
    rankD, rankN = len(dD), len(dN)
    assert dD == [1, 1, 1, 1]
    assert dN == [1, 1]
    assert rankD + rankN == F.rows

    # Image(D) is primitive of rank 4; ker(N) is primitive of rank 4.
    # Since ND=0, image(D) is contained in ker(N). Equal rank and
    # primitivity force equality as integral lattices.
    assert rankD == F.rows - rankN
    assert all(x == 1 for x in dD)
    assert all(x == 1 for x in dN)

    payload = {
        "stage": 350,
        "status": "H1_vanishes_for_every_finite_cyclic_reduction_of_Kab",
        "free_lattice": {
            "rank": F.rows,
            "action_matrix": jmat(F),
            "coboundary_matrix_F_minus_I": jmat(D),
            "norm_matrix": jmat(N),
            "smith_F_minus_I": dD,
            "smith_norm": dN,
            "rank_coboundary": rankD,
            "rank_norm": rankN,
            "integral_kernel_equals_image": True,
            "proof": [
                "N D = 0 gives im(D) subset ker(N).",
                "The Smith invariants of D are all 1, so im(D) is primitive.",
                "The Smith invariants of N are all 1, so ker(N) is primitive.",
                "Both lattices have rank 4; hence the inclusion is equality."
            ]
        },
        "all_moduli": {
            "claim": "H^1(C3, (Z/m)^6)=0 for every integer m>=1",
            "reason": "The integral exact sequence splits because its image and kernel are free abelian; tensoring with Z/m preserves exactness."
        },
        "torsion": {
            "summand": "Z/2",
            "claim": "H^1(C3, (Z/2)/m(Z/2))=0 for every m",
            "reason": "The reduction is either zero or Z/2, and multiplication by 3 is invertible on Z/2."
        },
        "conclusion": "H^1(C3, K_ab/m K_ab)=0 for every integer m>=1.",
        "checks": {
            "sigma_cubed_identity": True,
            "norm_times_coboundary_zero": True,
            "smith_decompositions_verified": UD * D * VD == SD and UN * N * VN == SN,
            "both_lattices_primitive": True,
            "equal_rank_and_inclusion": True
        },
        "scope_limits": [
            "This excludes detection by finite abelian quotients of K only.",
            "It does not exclude nonabelian finite quotients or prove H1(C3,K)=1.",
            "It does not determine singular link components."
        ],
        "verifier": "scripts/borromean_stage350_all_finite_abelian_coefficients.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Integral exactness certified: ker(norm)=im(sigma-I)")
    print("H1(C3, K_ab/m K_ab)=0 for every m >= 1")


if __name__ == "__main__":
    main()
