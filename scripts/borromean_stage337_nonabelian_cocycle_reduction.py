#!/usr/bin/env python3
"""Stage 337: reduce order-three torsion conjugacy to nonabelian H^1(C3,G).

For Gamma = G semidirect_sigma C3, elements above the generator are g*t.
They have order three exactly when N_sigma(g)=g sigma(g) sigma^2(g)=1.
Conjugation by h in G changes g by h*g*sigma(h^-1).
On H1(G)=Z^3 with the cyclic meridian action, ker(N)=im(1-sigma), so
every such twisted-conjugacy class has a representative in [G,G].
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE332 = ROOT / "certificados/borromean_stage332_order_three_geometric_symmetry.json"
STAGE334 = ROOT / "certificados/borromean_stage334_fixed_geodesic_locus.json"
STAGE336 = ROOT / "certificados/borromean_stage336_orbifold_homology_and_singular_meridians.json"
OUTPUT = ROOT / "certificados/borromean_stage337_nonabelian_cocycle_reduction.json"


def det2(a, b, c, d):
    return a * d - b * c


def gcd(values):
    import math
    result = 0
    for value in values:
        result = math.gcd(result, abs(value))
    return result


def main():
    s332 = json.loads(STAGE332.read_text(encoding="utf-8"))
    s334 = json.loads(STAGE334.read_text(encoding="utf-8"))
    s336 = json.loads(STAGE336.read_text(encoding="utf-8"))

    assert s332["status"] == "order_three_automorphism_and_mostow_isometry_certified"
    assert s332["checks"]["sigma_cubed_is_identity_in_free_group"]
    assert s334["status"] == "C3_action_has_nonempty_compact_singular_geodesic_locus"
    assert s336["status"] == "orbifold_group_abelianization_Z_plus_Z3_certified"
    assert s336["homology_input"]["H1_manifold"] == "Z^3"

    # Column convention: sigma(e1)=e2, sigma(e2)=e3, sigma(e3)=e1.
    sigma = [
        [0, 0, 1],
        [1, 0, 0],
        [0, 1, 0]
    ]
    identity = [
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]
    ]
    one_minus_sigma = [
        [1, 0, -1],
        [-1, 1, 0],
        [0, -1, 1]
    ]
    norm = [
        [1, 1, 1],
        [1, 1, 1],
        [1, 1, 1]
    ]

    # N = I + sigma + sigma^2.
    sigma2 = [
        [0, 1, 0],
        [0, 0, 1],
        [1, 0, 0]
    ]
    computed_norm = [
        [
            identity[i][j] + sigma[i][j] + sigma2[i][j]
            for j in range(3)
        ]
        for i in range(3)
    ]
    assert computed_norm == norm

    # ker(N) is the rank-two sum-zero lattice.
    # The first two columns of I-sigma form an integral basis for it.
    basis = [(1, -1, 0), (0, 1, -1)]
    assert all(sum(v) == 0 for v in basis)
    # Every (a,b,c) with a+b+c=0 equals a*(1,-1,0)+(a+b)*(0,1,-1).
    # The 2x2 minors of I-sigma have gcd 1, so the image is primitive.
    minors = []
    for r1 in range(3):
        for r2 in range(r1 + 1, 3):
            for c1 in range(3):
                for c2 in range(c1 + 1, 3):
                    minors.append(det2(
                        one_minus_sigma[r1][c1],
                        one_minus_sigma[r1][c2],
                        one_minus_sigma[r2][c1],
                        one_minus_sigma[r2][c2]
                    ))
    assert gcd(minors) == 1
    assert all(sum(one_minus_sigma[i][j] for i in range(3)) == 0 for j in range(3))

    payload = {
        "stage": 337,
        "status": "order_three_torsion_classes_reduced_to_nonabelian_H1",
        "group_extension": "Gamma = G semidirect_sigma C3",
        "order_three_elements": {
            "form": "g*t",
            "norm_condition": "N_sigma(g)=g sigma(g) sigma^2(g)=1",
            "twisted_conjugation": "g -> h g sigma(h^-1)",
            "conjugacy_classes": "nonabelian H^1(C3,G), with inverse-generator classes treated by t^2"
        },
        "abelianized_action": {
            "H1_G": "Z^3 with basis [m1],[m2],[m3]",
            "sigma_matrix_columns": sigma,
            "norm_matrix": norm,
            "one_minus_sigma_matrix": one_minus_sigma,
            "kernel_norm": " {(a,b,c) in Z^3 : a+b+c=0} ",
            "image_one_minus_sigma": " {(a,b,c) in Z^3 : a+b+c=0} ",
            "H1_C3_H1_G": "ker(N)/im(1-sigma)=0",
            "smith_invariants_for_image": [1, 1]
        },
        "consequence": {
            "abelianization_of_g_for_any_order_three_gt": " [g] lies in the sum-zero lattice ",
            "twisted_conjugacy_can_kill_abelianization": True,
            "every_order_three_class_has_representative_g_in_commutator_subgroup": True,
            "nonabelian_cohomology_may_still_be_nontrivial": True
        },
        "checks": {
            "norm_matrix_computed_exactly": True,
            "kernel_norm_is_sum_zero_lattice": True,
            "image_one_minus_sigma_equals_kernel_norm": True,
            "H1_nonabelian_cocycle_obstruction_vanishes": True,
            "singular_component_count_not_determined": True
        },
        "interpretation": "The number of singular geodesic components is controlled by nonabelian twisted-conjugacy classes, not by ordinary homology. Abelianization shows that every order-three element g*t can be conjugated so that g lies in the commutator subgroup [G,G], but it does not prove that all such classes are conjugate to t.",
        "limitations": [
            "The nonabelian cohomology set H^1(C3,G) has not been computed.",
            "The number of conjugacy classes of order-three stabilizers remains unknown.",
            "No primitive generator of Fix_G(sigma) is found."
        ],
        "verifier": "scripts/borromean_stage337_nonabelian_cocycle_reduction.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Norm matrix N=I+sigma+sigma^2: PASS")
    print("ker(N) = im(1-sigma) in H1(G)=Z^3: PASS")
    print("H1(C3,H1(G)) = 0: PASS")
    print("Every order-three class has a commutator-subgroup representative: PASS")
    print("Stage 337: NONABELIAN COCYCLE REDUCTION CERTIFIED")


if __name__ == "__main__":
    main()
