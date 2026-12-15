#!/usr/bin/env python3
"""Stage 330: transport the Stage 329 marking through C3 component symmetry.

Construct the three cyclically related Nielsen isomorphisms, verify their
inverse free-group maps, their relator identities, and their peripheral
meridian/longitude images. This certifies all three algebraic component
labels while preserving the fact that the triangulation itself does not
intrinsically distinguish one label.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TIETZE = ROOT / "certificados/borromean_stage318_tietze_loop_reduction.json"
OUTPUT = ROOT / "certificados/borromean_stage330_cyclic_peripheral_markings.json"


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


def cycle_name(name, k):
    if name not in {"m1", "m2", "m3"}:
        return name
    index = int(name[1:]) - 1
    return f"m{(index + k) % 3 + 1}"


def cycle_word(word, k):
    return [(cycle_name(name, k), sign) for name, sign in word]


def main():
    tietze = json.loads(TIETZE.read_text(encoding="utf-8"))
    unique_relators = []
    for row in tietze["remaining_relators"]:
        word = [(name, int(sign)) for name, sign in row]
        if word not in unique_relators:
            unique_relators.append(word)
    assert len(unique_relators) == 2
    A, B = unique_relators

    R = {
        1: [
            ("m2", 1), ("m3", -1), ("m2", -1), ("m3", 1), ("m1", 1),
            ("m3", -1), ("m2", 1), ("m3", 1), ("m2", -1), ("m1", -1)
        ],
        2: [
            ("m3", 1), ("m1", -1), ("m3", -1), ("m1", 1), ("m2", 1),
            ("m1", -1), ("m3", 1), ("m1", 1), ("m3", -1), ("m2", -1)
        ],
        3: [
            ("m1", 1), ("m2", -1), ("m1", -1), ("m2", 1), ("m3", 1),
            ("m2", -1), ("m1", 1), ("m2", 1), ("m1", -1), ("m3", -1)
        ]
    }
    phi_base = {
        "g68": [("m1", 1), ("m2", -1)],
        "g665": [("m1", 1)],
        "g668": [("m3", -1)]
    }
    psi_base = {
        "m1": [("g665", 1)],
        "m2": [("g68", -1), ("g665", 1)],
        "m3": [("g668", -1)]
    }
    C_base = [("m1", 1), ("m2", 1), ("m1", -1), ("m3", -1)]
    U_base = [("m1", 1), ("m2", 1), ("m3", -1)]
    V_base = [("m3", 1), ("m1", -1), ("m3", -1)]
    meridian_source = [("g665", 1)]
    longitude_source = [
        ("g68", -1), ("g665", 1), ("g668", 1),
        ("g665", -1), ("g68", 1), ("g668", -1)
    ]
    preferred = {
        1: [("m3", -1), ("m2", 1), ("m3", 1), ("m2", -1)],
        2: [("m1", -1), ("m3", 1), ("m1", 1), ("m3", -1)],
        3: [("m2", -1), ("m1", 1), ("m2", 1), ("m1", -1)]
    }

    results = {}
    for k in range(3):
        component = k + 1
        phi = {
            name: cycle_word(word, k)
            for name, word in phi_base.items()
        }
        # psi_k = psi_base composed with the inverse cyclic permutation.
        psi = {
            f"m{i}": psi_base[f"m{(i - k - 1) % 3 + 1}"]
            for i in (1, 2, 3)
        }

        for name, word in phi.items():
            assert substitute_word(word, psi) == [(name, 1)]
        for name, word in psi.items():
            assert substitute_word(word, phi) == [(name, 1)]

        image_A = substitute_word(A, phi)
        image_B = substitute_word(B, phi)
        C = cycle_word(C_base, k)
        target_A_index = (component + 1) % 3 + 1
        target_B_index = component % 3 + 1
        assert image_A == conjugate(C, inverse_word(R[target_A_index]))
        assert image_B == inverse_word(R[target_B_index])

        U = cycle_word(U_base, k)
        V = cycle_word(V_base, k)
        conjugator_R2 = [(f"m{(2 + k - 1) % 3 + 1}", -1)]
        R2 = R[target_B_index]
        R3 = R[target_A_index]
        R1 = R[component]
        P = reduce_word(
            conjugate(conjugator_R2, R2)
            + conjugate(V, R3)
        )
        assert R1 == conjugate(U, inverse_word(P))

        mu_image = substitute_word(meridian_source, phi)
        lambda_image = substitute_word(longitude_source, phi)
        assert mu_image == [(f"m{component}", 1)]
        assert lambda_image == inverse_word(preferred[component])

        results[str(component)] = {
            "phi": phi,
            "psi": psi,
            "relator_images": {
                "A_equals_C_R_inverse_Cinv": {
                    "target_relator": f"R{target_A_index}",
                    "C": C,
                    "image": image_A
                },
                "B_equals_R_inverse": {
                    "target_relator": f"R{target_B_index}",
                    "image": image_B
                }
            },
            "redundancy_identity": {
                "U": U,
                "V": V,
                "P": P,
                "identity": f"R{component} = U P^-1 U^-1"
            },
            "peripheral_images": {
                "mu": mu_image,
                "lambda": lambda_image,
                "preferred_longitude": preferred[component],
                "lambda_is_inverse_preferred": True
            },
            "checks": {
                "phi_psi_are_inverse_free_automorphisms": True,
                "both_semisimplicial_relators_match_wirtinger_relators": True,
                "remaining_wirtinger_relator_is_redundant": True,
                "peripheral_meridian_maps_to_component_meridian": True,
                "peripheral_longitude_maps_to_inverse_preferred_longitude": True
            }
        }

    assert len({tuple(results[str(i)]["peripheral_images"]["mu"][0]) for i in (1, 2, 3)}) == 3
    payload = {
        "stage": 330,
        "status": "three_cyclic_algebraic_peripheral_markings_certified",
        "component_markings": results,
        "checks": {
            "three_distinct_cyclic_component_labels": True,
            "all_three_maps_are_free_group_isomorphisms": True,
            "all_three_preserve_positive_meridian_and_inverse_preferred_longitude": True,
            "all_three_retain_orientation_compatible_peripheral_sign": True
        },
        "interpretation": "The same semisimplicial peripheral subgroup admits three explicit algebraic markings, one to each cyclic component label m1,m2,m3. This confirms that the algebraic isomorphism can be transported around the C3 symmetry, while no intrinsic geometric datum in the unmarked triangulation selects one label.",
        "limitations": [
            "The three markings are related by the cyclic symmetry of the Wirtinger presentation.",
            "No ambient homeomorphism or isotopy realizing any of the three algebraic maps is constructed.",
            "No geometric path from the semisimplicial basepoint to the diagram basepoint is supplied.",
            "The result does not break the C3 symmetry or identify a uniquely preferred component."
        ],
        "verifier": "scripts/borromean_stage330_cyclic_peripheral_markings.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    for component in (1, 2, 3):
        print(
            f"Component {component}: free-group isomorphism and peripheral marking: PASS"
        )
    print("Three cyclic component markings: PASS")
    print("Stage 330: C3-SYMMETRIC PERIPHERAL MARKINGS CERTIFIED")


if __name__ == "__main__":
    main()
