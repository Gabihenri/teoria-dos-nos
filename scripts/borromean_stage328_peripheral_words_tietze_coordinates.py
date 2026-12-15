#!/usr/bin/env python3
"""Stage 328: express the cusp peripheral words in the 3-generator Tietze basis.

Reverse the 670 elementary Tietze eliminations from Stage 318 and apply the
resulting substitutions to the original peripheral words from Stage 320.
This is an exact free-group word calculation; it does not identify the three
remaining generators with named Wirtinger meridians.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TIETZE = ROOT / "certificados/borromean_stage318_tietze_loop_reduction.json"
PERIPHERAL = ROOT / "certificados/borromean_peripheral_pi1_words.json"
OUTPUT = ROOT / "certificados/borromean_stage328_peripheral_words_tietze_coordinates.json"

REMAINING = {"g68", "g665", "g668"}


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


def substitute_word(word, substitutions):
    out = []
    for name, exponent in word:
        image = substitutions.get(name, [(name, 1)])
        out.extend(image if exponent == 1 else inverse_word(image))
    return reduce_word(out)


def main():
    tietze = json.loads(TIETZE.read_text(encoding="utf-8"))
    peripheral = json.loads(PERIPHERAL.read_text(encoding="utf-8"))
    assert tietze["checks"]["eliminations_performed"] == 670
    assert tietze["checks"]["remaining_generators"] == 3

    substitutions = {}
    # Reverse the elimination sequence so each right-hand side is expanded
    # through all generators eliminated later in the original sequence.
    for elimination in reversed(tietze["eliminations"]):
        expression = [
            (name, int(sign))
            for name, sign in elimination["expression"]
        ]
        substitutions[elimination["generator"]] = substitute_word(
            expression, substitutions
        )

    mu_entry = peripheral["peripheral_cycles"]["mu_strand"]
    lambda_entry = peripheral["peripheral_cycles"]["lambda_strand"]
    mu_raw = mu_entry.get("freely_reduced_word", mu_entry.get("word"))
    lambda_raw = lambda_entry.get("freely_reduced_word", lambda_entry.get("word"))
    assert mu_raw is not None and lambda_raw is not None
    mu_source = [(name, int(sign)) for name, sign in mu_raw]
    lambda_source = [(name, int(sign)) for name, sign in lambda_raw]
    mu = substitute_word(mu_source, substitutions)
    lam = substitute_word(lambda_source, substitutions)

    assert set(name for name, _ in mu + lam) <= REMAINING
    assert mu == [("g665", 1)]
    expected_lambda = [
        ("g68", -1), ("g665", 1), ("g668", 1),
        ("g665", -1), ("g68", 1), ("g668", -1)
    ]
    assert lam == expected_lambda

    commutator_left = [("g68", -1), ("g665", 1)]
    commutator_right = [("g668", 1)]
    commutator_word = reduce_word(
        commutator_left
        + commutator_right
        + inverse_word(commutator_left)
        + inverse_word(commutator_right)
    )
    assert lam == commutator_word

    payload = {
        "stage": 328,
        "status": "peripheral_words_expressed_exactly_in_three_generator_tietze_basis",
        "source_tietze_certificate": "certificados/borromean_stage318_tietze_loop_reduction.json",
        "source_peripheral_certificate": "certificados/borromean_peripheral_pi1_words.json",
        "eliminations_reversed": 670,
        "remaining_generators": sorted(REMAINING),
        "peripheral_words": {
            "mu_strand": {
                "original_length": len(mu_source),
                "reduced_word": mu,
                "reduced_length": len(mu)
            },
            "lambda_strand": {
                "original_length": len(lambda_source),
                "reduced_word": lam,
                "reduced_length": len(lam),
                "commutator_form": "[g68^-1 g665, g668]",
                "commutator_convention": "[a,b]=aba^-1b^-1"
            }
        },
        "checks": {
            "all_elimination_substitutions_reversed": True,
            "meridian_reduces_to_g665": True,
            "longitude_reduces_to_six_letter_word": True,
            "longitude_matches_exact_six_letter_expression": True,
            "longitude_is_commutator_of_g68_inverse_g665_and_g668": True,
            "both_words_use_only_remaining_generators": True
        },
        "interpretation": "The computational cusp meridian is represented by the single remaining generator g665 in the reduced presentation. Its longitude is g68^-1 g665 g668 g665^-1 g68 g668^-1. This is an exact coordinate description in the Tietze basis and may constrain a future marked identification.",
        "limitations": [
            "The generators g68, g665, g668 are not identified with m1, m2, m3.",
            "The expression of the peripheral words in a three-generator presentation is not a map to the Wirtinger presentation.",
            "No based path to a named diagram arc is constructed.",
            "The longitude's preferred normalization and orientation are understood only through the previous peripheral sign comparison."
        ],
        "verifier": "scripts/borromean_stage328_peripheral_words_tietze_coordinates.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Tietze eliminations reversed:", 670)
    print("mu_strand:", mu)
    print("lambda_strand:", lam)
    print("lambda = [g68^-1 g665, g668]: PASS")
    print("Stage 328: PERIPHERAL WORDS IN THREE-GENERATOR TIETZE BASIS")


if __name__ == "__main__":
    main()
