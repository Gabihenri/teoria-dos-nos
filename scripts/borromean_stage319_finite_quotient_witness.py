#!/usr/bin/env python3
"""Stage 319: certify nontriviality of the Stage 314 loop via an S3 quotient.

Reconstruct the S3 images of all 673 generators by reversing the 670
single-occurrence Tietze eliminations, then evaluate every original
semisimplicial relator and the original Stage 314 word exactly.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRESENTATION = ROOT / "certificados/borromean_semisimplicial_pi1_presentation.json"
TIETZE = ROOT / "certificados/borromean_stage318_tietze_loop_reduction.json"
STAGE314 = ROOT / "certificados/borromean_semisimplicial_dual_path_groupoid_stage314.json"
OUTPUT = ROOT / "certificados/borromean_stage319_S3_nontriviality_witness.json"

IDENTITY = (0, 1, 2)
# S3 elements as permutations: image of 0, 1, 2.
ASSIGNMENT_REDUCED = {
    "g68": IDENTITY,
    "g665": (1, 2, 0),  # (0 1 2)
    "g668": (0, 2, 1),  # (1 2)
}
TARGET_STAGE314 = [
    ("g181", -1), ("g141", 1), ("g142", -1),
    ("g52", 1), ("g51", -1), ("g581", -1), ("g185", 1)
]


def multiply(p, q):
    """Permutation product p*q, with composition p after q."""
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
        value = multiply(value, image if exponent == 1 else inverse(image))
    return value


def main():
    presentation = json.loads(PRESENTATION.read_text(encoding="utf-8"))
    tietze = json.loads(TIETZE.read_text(encoding="utf-8"))
    stage314 = json.loads(STAGE314.read_text(encoding="utf-8"))
    stage314_word = [(name, int(sign)) for name, sign in stage314["difference_loop"]["reduced_word"]]
    assert stage314_word == TARGET_STAGE314, ("Stage 314 target word mismatch", stage314_word, TARGET_STAGE314)
    assert tietze["checks"]["eliminations_are_single_occurrence_tietze_moves"]
    assert tietze["checks"]["eliminations_performed"] == 670
    assert tietze["target_residual"]

    all_generators = [row["name"] for row in presentation["generators"]]
    eliminated = {row["generator"] for row in tietze["eliminations"]}
    remaining = set(all_generators) - eliminated
    assert remaining == set(ASSIGNMENT_REDUCED), (remaining, set(ASSIGNMENT_REDUCED))

    assignment = dict(ASSIGNMENT_REDUCED)
    # Reverse the Tietze sequence: each expression uses generators present
    # immediately after its elimination, hence already assigned in reverse.
    for step in reversed(tietze["eliminations"]):
        assignment[step["generator"]] = evaluate(
            [(name, int(sign)) for name, sign in step["expression"]],
            assignment
        )
    assert set(assignment) == set(all_generators)

    original_relators = [
        [(name, int(sign)) for name, sign in row["word"]]
        for row in presentation["relators"]
    ]
    relator_images = [evaluate(word, assignment) for word in original_relators]
    failed = [
        {"index": i, "image": list(value)}
        for i, value in enumerate(relator_images) if value != IDENTITY
    ]
    assert not failed, ("S3 assignment does not satisfy all original relators", failed[:5])

    target_image = evaluate(TARGET_STAGE314, assignment)
    residual_image = evaluate(
        [(name, int(sign)) for name, sign in tietze["target_residual"]],
        assignment
    )
    assert target_image == residual_image
    assert target_image != IDENTITY, "The target word maps to identity; no witness."

    payload = {
        "stage": 319,
        "status": "NONTRIVIALITY_CERTIFIED_BY_FINITE_QUOTIENT",
        "group": "S3",
        "permutation_convention": "A permutation is stored as (image(0), image(1), image(2)); product p*q means p after q.",
        "reduced_generator_assignment": {
            name: list(value) for name, value in ASSIGNMENT_REDUCED.items()
        },
        "reconstructed_original_generator_count": len(assignment),
        "reconstructed_assignment": {
            name: list(assignment[name]) for name in sorted(assignment)
        },
        "checks": {
            "tietze_eliminations_reversed": len(tietze["eliminations"]),
            "original_generators": len(all_generators),
            "original_relators_checked": len(original_relators),
            "all_original_relators_map_to_identity": True,
            "target_image_matches_tietze_residual_image": True,
            "target_image_nonidentity": True
        },
        "target": {
            "stage314_word": TARGET_STAGE314,
            "independently_recomputed_stage314_word_matches": True,
            "image": list(target_image),
            "residual_after_stage318": tietze["target_residual"]
        },
        "interpretation": "The assignment defines a homomorphism from the original semisimplicial presentation to S3, and the Stage 314 difference-loop word has nonidentity image. Therefore that loop is nontrivial in the presented fundamental group.",
        "limitations": [
            "This conclusion concerns the unmarked semisimplicial presentation and the Stage 314 loop word.",
            "It does not identify the loop with a named Wirtinger meridian or establish a marked peripheral correspondence.",
            "The conclusion is conditional on the correctness of the semisimplicial presentation and the based word extraction already audited in prior stages."
        ],
        "verifier": "scripts/borromean_stage319_finite_quotient_witness.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Reconstructed S3 assignments:", len(assignment))
    print("Original relators checked:", len(original_relators))
    print("All original relators map to identity: PASS")
    print("Stage 314 target image:", target_image)
    print("Target image nonidentity: PASS")
    print("Stage 319: NONTRIVIALITY CERTIFIED BY FINITE QUOTIENT")


if __name__ == "__main__":
    main()
