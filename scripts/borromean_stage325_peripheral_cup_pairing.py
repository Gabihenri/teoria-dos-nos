#!/usr/bin/env python3
"""Stage 325: compute the integral cup-product pairing of cusp cocycles.

Uses the Alexander-Whitney cup product on the coherently oriented 24-triangle
knot-strand cusp. The orientation is the existing combinatorial orientation
from Stage 299; no comparison with the ambient orientation of Meilhan's
diagram is inferred.
"""
import json
from pathlib import Path

import borromean_strand_cusp_edge_orbits as cusp

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "certificados/borromean_stage325_peripheral_cup_pairing.json"


def main():
    def cochain_value_on_triangle_edge(cochain, triangle, a, b):
        corners = cusp.V[triangle]
        opposite_index = next(i for i, vertex in enumerate(corners)
                              if vertex not in (a, b))
        side_label = cusp.labels(triangle)[opposite_index]
        side = (triangle, side_label)
        edge_name = cusp.eid[side]
        edge_index = int(edge_name[1:])
        low, high = cusp.ends(side)
        assert {a, b} == {low, high}
        value = cochain[edge_index - 1]
        return value if (a, b) == (low, high) else -value

    def permutation_sign_to_sorted(corners):
        inversions = sum(
            corners[i] > corners[j]
            for i in range(len(corners))
            for j in range(i + 1, len(corners))
        )
        return -1 if inversions % 2 else 1

    def cup(a, b):
        total = 0
        for triangle, local_corners in cusp.V.items():
            # Use the global vertex ordering on every simplex. This is needed
            # because the local corner orderings are not globally compatible
            # across the face identifications of this Delta-complex.
            v0, v1, v2 = sorted(local_corners)
            orientation = (
                cusp.face_sign[triangle]
                * permutation_sign_to_sorted(local_corners)
            )
            total += (
                orientation
                * cochain_value_on_triangle_edge(a, triangle, v0, v1)
                * cochain_value_on_triangle_edge(b, triangle, v1, v2)
            )
        return total

    cocycles = {
        "u_mu": cusp.u_mu,
        "u_lambda": cusp.u_lambda
    }
    names = ("u_mu", "u_lambda")
    pairing = [
        [cup(cocycles[a], cocycles[b]) for b in names]
        for a in names
    ]

    assert pairing[0][0] == 0
    assert pairing[1][1] == 0
    assert pairing[0][1] == -pairing[1][0]
    assert abs(pairing[0][1]) == 1

    # Verify the period matrix, which certifies the integral H1 basis.
    cycles = (cusp.mu, cusp.lam)
    periods = [
        [sum(cocycles[name][int(edge[1:]) - 1] * coeff
             for edge, coeff in cycle.items())
         for cycle in cycles]
        for name in names
    ]
    assert periods == [[1, 0], [0, 1]]

    payload = {
        "stage": 325,
        "status": "integral_peripheral_cup_pairing_computed",
        "surface": {
            "triangles": len(cusp.V),
            "edges": len(cusp.orbits),
            "vertices": len(set(v for triangle in cusp.V.values() for v in triangle)),
            "orientation_source": "Coherent combinatorial face_sign assignment from Stage 299; global sign is the chosen cusp orientation."
        },
        "cohomology_basis": ["u_mu", "u_lambda"],
        "homology_basis": ["mu_s", "lambda_s"],
        "period_pairing_matrix": periods,
        "alexander_whitney_cup_product_matrix": pairing,
        "checks": {
            "mu_cocycle_cup_itself_zero": pairing[0][0] == 0,
            "lambda_cocycle_cup_itself_zero": pairing[1][1] == 0,
            "cup_pairing_skew_symmetric": pairing[0][1] == -pairing[1][0],
            "absolute_fundamental_pairing_one": abs(pairing[0][1]) == 1,
            "period_matrix_is_identity": periods == [[1, 0], [0, 1]]
        },
        "interpretation": "The two integral peripheral cocycles form a unimodular symplectic basis of H^1 of the cusp torus. The sign of the cup pairing is relative to the chosen coherent combinatorial cusp orientation.",
        "limitations": [
            "The global sign of the cusp orientation has not been tied to a marked ambient orientation in the Meilhan diagram.",
            "This is a cohomological calculation on the cusp torus, not a based pi1 identification.",
            "The calculation does not identify the knot-strand cusp with m1, m2, or m3.",
            "No conclusion about the preferred-longitude orientation in the diagram follows without an oriented marked map."
        ],
        "verifier": "scripts/borromean_stage325_peripheral_cup_pairing.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Peripheral period matrix:", periods)
    print("Alexander-Whitney cup-product matrix:", pairing)
    print("Cup pairing is skew-symmetric: PASS")
    print("Absolute fundamental pairing is 1: PASS")
    print("Stage 325: INTEGRAL PERIPHERAL CUP PAIRING CERTIFIED")


if __name__ == "__main__":
    main()
