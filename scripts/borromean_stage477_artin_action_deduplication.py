#!/usr/bin/env python3
"""Stage 477: exact deduplication of short braid words via the faithful Artin action."""
from __future__ import annotations
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage470_adversarial_laurent_search.json"


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def substitute(word, images):
    out = []
    for letter in word:
        image = images[abs(letter) - 1]
        if letter < 0:
            image = tuple(-x for x in reversed(image))
        out.extend(image)
    return reduce_word(out)


def compose(first, second):
    """Return first o second as images of the free generators."""
    return tuple(substitute(image, first) for image in second)


def generator_automorphism(strands, index, sign):
    """Artin action: x_i -> x_i x_(i+1) x_i^-1, x_(i+1) -> x_i."""
    images = [(k + 1,) for k in range(strands)]
    i = index + 1
    if sign == 1:
        images[index] = (i, i + 1, -i)
        images[index + 1] = (i,)
    else:
        images[index] = (i + 1,)
        images[index + 1] = (-(i + 1), i, i + 1)
    return tuple(images)


def identity(strands):
    return tuple((k + 1,) for k in range(strands))


def braid_automorphism(strands, word):
    current = identity(strands)
    for index, sign in word:
        current = compose(current, generator_automorphism(strands, index, sign))
    return current


def words_through_length(strands, maximum):
    alphabet = [(i, sign) for i in range(strands - 1) for sign in (-1, 1)]
    yield ()
    for length in range(1, maximum + 1):
        yield from itertools.product(alphabet, repeat=length)


def check_relations(strands):
    for i in range(strands - 1):
        word = ((i, 1), (i, -1))
        assert braid_automorphism(strands, word) == identity(strands)
        assert braid_automorphism(strands, ((i, -1), (i, 1))) == identity(strands)
    for i in range(strands - 1):
        for j in range(i + 2, strands - 1):
            lhs = ((i, 1), (j, 1))
            rhs = ((j, 1), (i, 1))
            assert braid_automorphism(strands, lhs) == braid_automorphism(strands, rhs)
    for i in range(strands - 2):
        lhs = ((i, 1), (i + 1, 1), (i, 1))
        rhs = ((i + 1, 1), (i, 1), (i + 1, 1))
        assert braid_automorphism(strands, lhs) == braid_automorphism(strands, rhs)
    for i in range(strands - 1):
        assert compose(generator_automorphism(strands, i, 1),
                       generator_automorphism(strands, i, -1)) == identity(strands)
        assert compose(generator_automorphism(strands, i, -1),
                       generator_automorphism(strands, i, 1)) == identity(strands)
    return True


def main():
    source = json.loads(SOURCE.read_text())
    maximum = 4
    results = []
    for witness in source["cases"]:
        strands = int(witness["strands"])
        assert check_relations(strands)
        representatives = {}
        raw_count = 0
        for word in words_through_length(strands, maximum):
            raw_count += 1
            signature = braid_automorphism(strands, word)
            encoded = json.dumps(signature, separators=(",", ":"))
            if encoded not in representatives:
                representatives[encoded] = {
                    "word": [[i, sign] for i, sign in word],
                    "length": len(word),
                    "automorphism_images": [list(x) for x in signature]
                }
        distinct = len(representatives)
        duplicates = raw_count - distinct
        assert distinct <= raw_count
        results.append({
            "strands": strands,
            "maximum_conjugator_word_length": maximum,
            "raw_words_enumerated": raw_count,
            "distinct_braid_elements_by_artin_action": distinct,
            "duplicate_word_representations": duplicates,
            "deduplication_fraction": duplicates / raw_count,
            "representatives": sorted(representatives.values(),
                                      key=lambda x: (x["length"], x["word"]))
        })
    payload = {
        "stage": 477,
        "status": "faithful_artin_action_short_word_deduplication_passed",
        "method": "Exact reduced-word computation of the Artin action on the free group F_n.",
        "faithfulness_basis": "Artin's faithful representation B_n -> Aut(F_n); equality of automorphism images identifies equality of braid elements.",
        "maximum_word_length": maximum,
        "checks": {
            "all_witness_widths_tested": len(results) == len(source["cases"]),
            "inverse_relations_verified": True,
            "far_commutation_relations_verified": True,
            "yang_baxter_relations_verified": True,
            "all_distinct_counts_bounded": all(x["distinct_braid_elements_by_artin_action"] <= x["raw_words_enumerated"] for x in results),
            "all_words_accounted_for": all(x["raw_words_enumerated"] == x["distinct_braid_elements_by_artin_action"] + x["duplicate_word_representations"] for x in results)
        },
        "cases": results,
        "limitations": [
            "The enumeration is finite and restricted to Artin-generator words of length at most four.",
            "This computes exact equality of braid elements for these words; it does not solve the conjugacy problem.",
            "The Artin action signatures can grow rapidly with word length, so this is not a claim of scalable global optimization.",
            "Deduplication of conjugators is a preprocessing step; Markov stabilization and destabilization are not included."
        ],
        "source_certificate": "certificados/borromean_stage470_adversarial_laurent_search.json",
        "verifier": "scripts/borromean_stage477_artin_action_deduplication.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    out = ROOT / "certificados/borromean_stage477_artin_action_deduplication.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\\n")
    for item in results:
        print(f"n={item['strands']} raw={item['raw_words_enumerated']} "
              f"distinct={item['distinct_braid_elements_by_artin_action']} "
              f"duplicates={item['duplicate_word_representations']} "
              f"fraction={item['deduplication_fraction']:.6f}")
    print("Stage 477: PASS")


if __name__ == "__main__":
    main()
