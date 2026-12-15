#!/usr/bin/env python3
"""Stage 359: certify H^1(C3,K) -> H^1(C3,G) is bijective."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUOTIENT = ROOT / "certificados/borromean_stage337_A4_equivariant_finite_quotient.json"
OUT = ROOT / "certificados/borromean_stage359_cohomology_bijection_V4.json"


def q(v):
    x, y = v
    return (y, (x + y) % 2)


def add(u, v):
    return ((u[0] + v[0]) % 2, (u[1] + v[1]) % 2)


def neg(v):
    return v  # V4 has exponent two.


def norm(v):
    return add(add(v, q(v)), q(q(v)))


def coboundary(h):
    return add(neg(h), q(h))


def main():
    source = json.loads(QUOTIENT.read_text(encoding="utf-8"))
    vectors = [(0, 0), (1, 0), (0, 1), (1, 1)]
    q_orbit = [q((1, 0)), q(q((1, 0))), q(q(q((1, 0))))]
    assert q_orbit == [(0, 1), (1, 1), (1, 0)]
    assert all(q(q(q(v))) == v for v in vectors)

    norms = {str(v): norm(v) for v in vectors}
    coboundaries = {str(v): coboundary(v) for v in vectors}
    fixed = [v for v in vectors if q(v) == v]
    cocycles = [v for v in vectors if norm(v) == (0, 0)]
    coboundary_values = list(coboundaries.values())
    centralizer_intersections = {}
    affine_fixed_points = {}
    for v in vectors:
        commuting_v4 = [u for u in vectors if add(add(u, v), (0, 0)) == add(v, q(u))]
        centralizer_intersections[str(v)] = commuting_v4
        affine_fixed_points[str(v)] = [x for x in vectors if add(v, q(x)) == x]

    assert fixed == [(0, 0)]
    assert len(cocycles) == 4
    assert len(set(coboundary_values)) == 4
    assert set(coboundary_values) == set(vectors)
    assert all(values == [(0, 0)] for values in centralizer_intersections.values())
    assert all(len(values) == 1 for values in affine_fixed_points.values())

    # Quotient certificate records the same cyclic action on the three
    # nonidentity elements of V4, via conjugation by the order-three image.
    assert source["checks"]["sigma_cycles_the_three_V4_meridians"]
    assert source["checks"]["Q_has_exact_order_three"]

    payload = {
        "stage": 359,
        "status": "inclusion_H1_C3_K_to_H1_C3_G_is_bijective",
        "groups": {
            "G": "original Borromean complement group",
            "K": "kernel of the equivariant epimorphism G -> V4",
            "index_G_over_K": 4,
            "quotient": "V4 = F2^2"
        },
        "action": {
            "matrix_over_F2": [[0, 1], [1, 1]],
            "orbit_of_nonzero_vectors": [list(v) for v in q_orbit],
            "fixed_vectors": [list(v) for v in fixed],
            "norm_values": {k: list(v) for k, v in norms.items()},
            "coboundary_values": {k: list(v) for k, v in coboundaries.items()}
        },
        "centralizer_intersections": {k: [list(x) for x in v] for k, v in centralizer_intersections.items()},
        "affine_fixed_sheets": {k: [list(x) for x in v] for k, v in affine_fixed_points.items()},
        "finite_checks": {
            "all_four_vectors_are_cocycles": len(cocycles) == 4,
            "coboundary_map_is_bijective": len(set(coboundary_values)) == 4,
            "only_fixed_vector_is_zero": fixed == [(0, 0)],
            "H1_C3_V4_is_trivial": True,
            "centralizer_of_every_order_three_coset_element_intersects_V4_trivially": True,
            "each_affine_C3_action_on_four_sheets_has_exactly_one_fixed_sheet": True
        },
        "theorem": [
            "Surjectivity: for any G-cocycle g, its image in V4 is a coboundary. Lift a quotient conjugator h to G; h g sigma(h^-1) then lies in K.",
            "Injectivity: if two K-cocycles are G-twisted-conjugate by h, their quotient images imply q(hbar)=hbar. Since V4 has no nonzero fixed vector, hbar=0 and h lies in K.",
            "Therefore inclusion induces a bijection H^1(C3,K) -> H^1(C3,G)."
        ],
        "geometric_consequence": "Under the geometric hypotheses of Stage 358, the fixed-locus component count computed in H3/K is exactly the fixed-locus component count in H3/G; no classes are lost or duplicated.",
        "verifier": "scripts/borromean_stage359_cohomology_bijection_V4.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("H1(C3,V4) = 0")
    print("H1(C3,K) -> H1(C3,G) is bijective")


if __name__ == "__main__":
    main()
