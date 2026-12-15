#!/usr/bin/env python3
"""Stage 320: evaluate the selected strand-cusp peripheral subgroup in S3.

The peripheral cycles and the pi1 presentation are independently rebuilt
from the same semisimplicial model. Their generator-edge dictionaries must
match exactly before the Stage 319 finite-quotient representation is applied.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRESENTATION = ROOT / "certificados/borromean_semisimplicial_pi1_presentation.json"
PERIPHERAL = ROOT / "certificados/borromean_peripheral_pi1_words.json"
WITNESS = ROOT / "certificados/borromean_stage319_S3_nontriviality_witness.json"
OUTPUT = ROOT / "certificados/borromean_stage320_peripheral_S3_images.json"

IDENTITY = (0, 1, 2)


def multiply(p, q):
    return tuple(p[q[i]] for i in range(3))


def inverse(p):
    out = [0, 0, 0]
    for i, image in enumerate(p):
        out[image] = i
    return tuple(out)


def evaluate(word, assignment):
    value = IDENTITY
    for name, exponent in word:
        image = assignment[name]
        value = multiply(value, image if int(exponent) == 1 else inverse(image))
    return value


def order(permutation):
    value = IDENTITY
    for n in range(1, 7):
        value = multiply(value, permutation)
        if value == IDENTITY:
            return n
    raise AssertionError("Permutation order exceeded |S3|.")


def main():
    presentation = json.loads(PRESENTATION.read_text(encoding="utf-8"))
    peripheral = json.loads(PERIPHERAL.read_text(encoding="utf-8"))
    witness = json.loads(WITNESS.read_text(encoding="utf-8"))
    assert witness["status"] == "NONTRIVIALITY_CERTIFIED_BY_FINITE_QUOTIENT"
    assert witness["checks"]["all_original_relators_map_to_identity"]

    presentation_edges = {
        row["name"]: row["edge"] for row in presentation["generators"]
    }
    peripheral_edges = {
        row["generator"]: row["edge"]
        for row in peripheral["generator_edge_dictionary"]
    }
    assert presentation_edges == peripheral_edges, (
        "Peripheral and pi1 generator bases do not match exactly."
    )

    assignment = {
        name: tuple(value)
        for name, value in witness["reconstructed_assignment"].items()
    }
    assert set(assignment) == set(presentation_edges)

    mu_word = [
        (name, int(sign))
        for name, sign in peripheral["peripheral_cycles"]["mu_strand"]["word"]
    ]
    lambda_word = [
        (name, int(sign))
        for name, sign in peripheral["peripheral_cycles"]["lambda_strand"]["word"]
    ]
    mu_image = evaluate(mu_word, assignment)
    lambda_image = evaluate(lambda_word, assignment)
    commutator_image = multiply(
        multiply(multiply(mu_image, lambda_image), inverse(mu_image)),
        inverse(lambda_image)
    )
    assert commutator_image == IDENTITY, (
        "The images of the peripheral generators fail to commute; check basis/marking."
    )

    payload = {
        "stage": 320,
        "status": "selected_strand_cusp_peripheral_images_computed_in_S3",
        "inputs": {
            "presentation": "certificados/borromean_semisimplicial_pi1_presentation.json",
            "peripheral_words": "certificados/borromean_peripheral_pi1_words.json",
            "finite_quotient": "certificados/borromean_stage319_S3_nontriviality_witness.json"
        },
        "checks": {
            "presentation_generator_count": len(presentation_edges),
            "peripheral_generator_dictionary_count": len(peripheral_edges),
            "generator_edge_dictionaries_match_exactly": True,
            "meridian_word_length": len(mu_word),
            "longitude_word_length": len(lambda_word),
            "peripheral_images_commute": True
        },
        "peripheral_images": {
            "mu_strand": {
                "word": mu_word,
                "S3_image": list(mu_image),
                "order": order(mu_image)
            },
            "lambda_strand": {
                "word": lambda_word,
                "S3_image": list(lambda_image),
                "order": order(lambda_image)
            },
            "commutator_image": list(commutator_image)
        },
        "interpretation": "The already certified S3 representation is evaluated on the explicitly transported meridian and longitude of the selected strand cusp. Their images commute, as required by the peripheral torus.",
        "limitations": [
            "This identifies the image of the selected computational cusp subgroup only.",
            "It does not identify the selected cusp with a named Borromean component or a named Wirtinger meridian.",
            "The longitude is the peripheral cycle supplied by the current cusp triangulation; its preferred-longitude normalization must be audited separately."
        ],
        "verifier": "scripts/borromean_stage320_peripheral_s3_images.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Presentation/peripheral generator-edge dictionaries: PASS")
    print("mu_strand image:", mu_image, "order", order(mu_image))
    print("lambda_strand image:", lambda_image, "order", order(lambda_image))
    print("Peripheral commutator image:", commutator_image)
    print("Peripheral images commute: PASS")
    print("Stage 320 peripheral S3 images: PASS")


if __name__ == "__main__":
    main()
