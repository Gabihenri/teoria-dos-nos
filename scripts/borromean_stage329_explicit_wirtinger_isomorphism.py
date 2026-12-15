#!/usr/bin/env python3
"""Stage 329: explicit free-group isomorphism to the Borromean Wirtinger group.

The Tietze-reduced semisimplicial presentation has three generators and two
distinct relators. We construct an explicit Nielsen automorphism to the
three-meridian Wirtinger basis, verify the two relators map to R2,R3^{-1},
and prove R1 is in the normal closure of R2,R3 by an exact free-group identity.
We also verify the peripheral meridian/longitude images.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TIETZE = ROOT / "certificados/borromean_stage318_tietze_loop_reduction.json"
PERIPHERAL = ROOT / "certificados/borromean_stage328_peripheral_words_tietze_coordinates.json"
OUTPUT = ROOT / "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1][0] == letter[0] and out[-1][1] == -letter[1]:
            out.pop()
        else:
            out.append(letter)
    return out


def inverse_word(word):
    return [(name, -sign) for name, sign in reversed(word)]


def substitute_word(word, mapping):
    out = []
    for name, sign in word:
        image = mapping[name]
        out.extend(image if sign == 1 else inverse_word(image))
    return reduce_word(out)


def conjugate(u, word):
    return reduce_word(u + word + inverse_word(u))


def main():
    tietze = json.loads(TIETZE.read_text(encoding="utf-8"))
    peripheral = json.loads(PERIPHERAL.read_text(encoding="utf-8"))
    assert tietze["checks"]["remaining_generators"] == 3
    assert tietze["checks"]["remaining_relators"] == 14

    unique_relators = []
    for row in tietze["remaining_relators"]:
        word = [(name, int(sign)) for name, sign in row]
        if word not in unique_relators:
            unique_relators.append(word)
    assert len(unique_relators) == 2
    A, B = unique_relators

    # Audited three-meridian Wirtinger relators from Meilhan Example 3.6
    # after eliminating n1,n2,n3, as recorded in diary Stage 186.
    R1 = [
        ("m2", 1), ("m3", -1), ("m2", -1), ("m3", 1), ("m1", 1),
        ("m3", -1), ("m2", 1), ("m3", 1), ("m2", -1), ("m1", -1)
    ]
    R2 = [
        ("m3", 1), ("m1", -1), ("m3", -1), ("m1", 1), ("m2", 1),
        ("m1", -1), ("m3", 1), ("m1", 1), ("m3", -1), ("m2", -1)
    ]
    R3 = [
        ("m1", 1), ("m2", -1), ("m1", -1), ("m2", 1), ("m3", 1),
        ("m2", -1), ("m1", 1), ("m2", 1), ("m1", -1), ("m3", -1)
    ]

    # Nielsen automorphism phi: semisimplicial Tietze generators -> Wirtinger.
    phi = {
        "g68": [("m1", 1), ("m2", -1)],
        "g665": [("m1", 1)],
        "g668": [("m3", -1)]
    }
    # Its explicit inverse psi: Wirtinger generators -> semisimplicial Tietze.
    psi = {
        "m1": [("g665", 1)],
        "m2": [("g68", -1), ("g665", 1)],
        "m3": [("g668", -1)]
    }

    # Verify phi and psi are inverse automorphisms of the free groups.
    for name, word in phi.items():
        assert substitute_word(word, psi) == [(name, 1)]
    for name, word in psi.items():
        assert substitute_word(word, phi) == [(name, 1)]

    image_A = substitute_word(A, phi)
    image_B = substitute_word(B, phi)

    # Exact conjugacy certificates:
    # phi(A) = C R3^-1 C^-1, phi(B) = R2^-1.
    C = [("m1", 1), ("m2", 1), ("m1", -1), ("m3", -1)]
    assert image_A == conjugate(C, inverse_word(R3))
    assert image_B == inverse_word(R2)

    # R1 is redundant: define
    # P = (m2^-1 R2 m2) * (V R3 V^-1), then
    # R1 = U P^-1 U^-1.
    U = [("m1", 1), ("m2", 1), ("m3", -1)]
    V = [("m3", 1), ("m1", -1), ("m3", -1)]
    P = reduce_word(
        conjugate([("m2", -1)], R2)
        + conjugate(V, R3)
    )
    assert R1 == conjugate(U, inverse_word(P))

    # The peripheral cycles from Stage 328.
    mu_source = [
        (name, int(sign))
        for name, sign in peripheral["peripheral_words"]["mu_strand"]["reduced_word"]
    ]
    lambda_source = [
        (name, int(sign))
        for name, sign in peripheral["peripheral_words"]["lambda_strand"]["reduced_word"]
    ]
    mu_image = substitute_word(mu_source, phi)
    lambda_image = substitute_word(lambda_source, phi)

    preferred_lambda_1 = [
        ("m3", -1), ("m2", 1), ("m3", 1), ("m2", -1)
    ]
    assert mu_image == [("m1", 1)]
    assert lambda_image == inverse_word(preferred_lambda_1)

    payload = {
        "stage": 329,
        "status": "explicit_nielsen_isomorphism_to_wirtinger_presentation_certified",
        "source_presentation": {
            "generators": ["g68", "g665", "g668"],
            "original_relators": 14,
            "distinct_relators": 2,
            "distinct_relators_after_tietze": [
                A, B
            ]
        },
        "target_presentation": {
            "generators": ["m1", "m2", "m3"],
            "relators": {"R1": R1, "R2": R2, "R3": R3},
            "source": "Meilhan, Example 3.6, with Tietze elimination recorded in diary Stage 186"
        },
        "free_group_automorphism": {
            "phi_semisimplicial_to_wirtinger": phi,
            "psi_wirtinger_to_semisimplicial": psi,
            "phi_psi_are_mutual_inverses": True
        },
        "relator_images": {
            "phi_A": image_A,
            "phi_A_conjugacy": {
                "equals": "C R3^-1 C^-1",
                "C": C
            },
            "phi_B": image_B,
            "phi_B_identity": "R2^-1"
        },
        "redundant_wirtinger_relator_certificate": {
            "U": U,
            "V": V,
            "P": P,
            "identity": "R1 = U P^-1 U^-1",
            "P_definition": "(m2^-1 R2 m2) (V R3 V^-1)",
            "R1_in_normal_closure_of_R2_R3": True
        },
        "peripheral_images": {
            "mu_strand_image": mu_image,
            "lambda_strand_image": lambda_image,
            "preferred_lambda_1": preferred_lambda_1,
            "lambda_image_equals_inverse_preferred_lambda_1": True
        },
        "checks": {
            "two_distinct_semisimplicial_relators": True,
            "phi_and_psi_are_inverse_free_group_automorphisms": True,
            "phi_A_is_conjugate_to_R3_inverse": True,
            "phi_B_equals_R2_inverse": True,
            "R1_is_in_normal_closure_of_R2_R3": True,
            "peripheral_meridian_maps_to_m1": True,
            "peripheral_longitude_maps_to_inverse_preferred_lambda1": True
        },
        "interpretation": "The Tietze-reduced semisimplicial presentation is explicitly isomorphic to the full three-meridian Borromean Wirtinger presentation. Under this algebraic marking, the strand-cusp meridian maps to m1 and its longitude maps to the inverse of the preferred longitude of component 1, exactly the orientation-compatible sign from Stage 327.",
        "limitations": [
            "The component label m1 is one explicit choice among the three cyclically symmetric labels; no intrinsic geometric feature selects it over m2 or m3.",
            "The free-group isomorphism is an algebraic marked presentation map; it is not an explicit ambient homeomorphism or isotopy.",
            "No geometric path between the semisimplicial basepoint and the diagrammatic basepoint has been constructed.",
            "The result identifies the peripheral subgroup algebraically, not the precise geometric embedding of the cusp into the diagram."
        ],
        "verifier": "scripts/borromean_stage329_explicit_wirtinger_isomorphism.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Distinct semisimplicial relators:", len(unique_relators))
    print("phi and psi are inverse free-group automorphisms: PASS")
    print("phi(A) = C R3^-1 C^-1: PASS")
    print("phi(B) = R2^-1: PASS")
    print("R1 belongs to normal closure of R2,R3: PASS")
    print("mu_strand -> m1: PASS")
    print("lambda_strand -> preferred lambda_1 inverse: PASS")
    print("Stage 329: EXPLICIT ALGEBRAIC PERIPHERAL WIRTINGER ISOMORPHISM")


if __name__ == "__main__":
    main()
