#!/usr/bin/env python3
"""Stage 356: exhaustive short preimages of the nontrivial A5 cocycle."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KERNEL = ROOT / "certificados/borromean_stage342_reidemeister_schreier_kernel.json"
LIFT = ROOT / "certificados/borromean_stage353_A5_cocycle_lift_attempt.json"
OUT = ROOT / "certificados/borromean_stage356_short_A5_preimage_norm_search.json"
NAMES = [f"s{i}" for i in range(1, 10)]
ID = (0, 1, 2, 3, 4)


def reduce_word(word):
    out = []
    for name, exponent in word:
        if out and out[-1][0] == name and out[-1][1] == -exponent:
            out.pop()
        else:
            out.append((name, exponent))
    return out


def inverse_word(word):
    return [(name, -exponent) for name, exponent in reversed(word)]


def multiply_words(*words):
    return reduce_word([letter for word in words for letter in word])


def pmul(p, q):
    return tuple(p[q[i]] for i in range(5))


def pinv(p):
    out = [0] * 5
    for i, x in enumerate(p):
        out[x] = i
    return tuple(out)


def evaluate_permutation(word, images):
    value = ID
    for name, exponent in word:
        image = images[name]
        value = pmul(value, image if exponent == 1 else pinv(image))
    return value


def apply_sigma(word, action):
    pieces = []
    for name, exponent in word:
        image = action[name]
        pieces.extend(image if exponent == 1 else inverse_word(image))
    return reduce_word(pieces)


def exponent_vector(word):
    return [sum(e for name, e in word if name == g) for g in NAMES]


def main():
    kernel = json.loads(KERNEL.read_text(encoding="utf-8"))
    lift = json.loads(LIFT.read_text(encoding="utf-8"))
    rho = {name: tuple(value) for name, value in
           lift["chosen_equivariant_representation"]["rho"].items()}
    target = pinv(tuple(lift["chosen_equivariant_representation"]["tau"]))
    schreier = kernel["kernel_presentation"]["generators"]
    action = {name: [(g, int(e)) for g, e in word]
              for name, word in
              kernel["induced_sigma"]["generator_images"].items()}

    images = {}
    for name, word in schreier.items():
        images[name] = evaluate_permutation(
            [(g, int(e)) for g, e in word], rho)

    alphabet = [(name, exponent) for name in NAMES for exponent in (1, -1)]
    layer = [[]]
    by_length = []
    total_preimages = 0
    zero_exponent_norms = 0
    identity_norms = 0
    best_any = None
    best_zero = None
    zero_candidates = []

    for length in range(5):
        found = 0
        for word in layer:
            if evaluate_permutation(word, images) != target:
                continue
            found += 1
            total_preimages += 1
            sigma_word = apply_sigma(word, action)
            sigma2_word = apply_sigma(sigma_word, action)
            norm = multiply_words(word, sigma_word, sigma2_word)
            assert evaluate_permutation(norm, images) == ID
            vector = exponent_vector(norm)
            zero = all(x == 0 for x in vector)
            candidate = {
                "word": word,
                "norm": norm,
                "norm_length": len(norm),
                "norm_exponent_vector": vector
            }
            if best_any is None or len(norm) < best_any["norm_length"]:
                best_any = candidate
            if zero:
                zero_exponent_norms += 1
                zero_candidates.append(candidate)
                if best_zero is None or len(norm) < best_zero["norm_length"]:
                    best_zero = candidate
            if not norm:
                identity_norms += 1

        by_length.append({
            "word_length": length,
            "reduced_words_examined": len(layer),
            "preimages_of_tau_inverse": found
        })
        if length < 4:
            next_layer = []
            for word in layer:
                for letter in alphabet:
                    if word and word[-1] == (letter[0], -letter[1]):
                        continue
                    next_layer.append(word + [letter])
            layer = next_layer

    assert [x["reduced_words_examined"] for x in by_length] == [
        1, 18, 306, 5202, 88434]
    assert [x["preimages_of_tau_inverse"] for x in by_length] == [
        0, 0, 5, 89, 1451]
    assert total_preimages == 1545
    assert zero_exponent_norms == 14
    assert identity_norms == 0
    assert best_any["norm_length"] == 8
    assert best_zero["norm_length"] == 24

    def encode(candidate):
        return {
            "word": [[g, e] for g, e in candidate["word"]],
            "norm_word": [[g, e] for g, e in candidate["norm"]],
            "norm_length": candidate["norm_length"],
            "norm_exponent_vector": candidate["norm_exponent_vector"]
        }

    payload = {
        "stage": 356,
        "status": "exhaustive_short_preimage_search_no_cocycle_found",
        "target": "tau^-1 in A5",
        "maximum_preimage_word_length": 4,
        "enumeration_by_length": by_length,
        "totals": {
            "reduced_words_examined": sum(x["reduced_words_examined"]
                                          for x in by_length),
            "preimages_of_tau_inverse": total_preimages,
            "preimages_with_zero_exponent_norm": zero_exponent_norms,
            "preimages_with_freely_trivial_norm": identity_norms
        },
        "best_norm_among_all_preimages": encode(best_any),
        "best_norm_among_zero_exponent_preimages": encode(best_zero),
        "all_zero_exponent_norm_candidates": [encode(x) for x in zero_candidates],
        "checks": {
            "all_words_reduced_and_enumerated_through_length_four": True,
            "norms_map_to_identity_in_A5": True,
            "no_freely_trivial_norm_found": identity_norms == 0
        },
        "interpretation": [
            "The search is exhaustive only for preimages of word length at most four.",
            "A zero exponent vector is necessary but not sufficient for a norm to be trivial in K.",
            "No freely trivial norm was found in this finite search.",
            "This does not decide whether the A5 cocycle lifts to a cocycle in K."
        ],
        "verifier": "scripts/borromean_stage356_short_A5_preimage_norm_search.py"
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Reduced words:", payload["totals"]["reduced_words_examined"])
    print("A5 preimages:", total_preimages)
    print("Zero-exponent norms:", zero_exponent_norms)
    print("Best norm length:", best_any["norm_length"])
    print("Best zero-exponent norm length:", best_zero["norm_length"])


if __name__ == "__main__":
    main()
