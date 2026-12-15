#!/usr/bin/env python3
"""Stage 338: bounded free-group cocycle experiment.

This is deliberately NOT a classification in G.  It enumerates reduced words
of length <= 5 in F(a,b,c), checks N_sigma(w)=1 by literal free reduction,
and finds a free-group coboundary witness w=h^{-1}sigma(h), with |h|<=6,
for every such candidate.  Cocycle solutions in the quotient G whose norm is
a nontrivial relator are outside this search.
"""
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "certificados/borromean_stage338_bounded_free_cocycle_search.json"
GENERATORS = ("a", "b", "c")  # a=g68, b=g665, c=g668
LETTERS = tuple((g, s) for g in GENERATORS for s in (1, -1))
SIGMA = {
    "a": (("a", -1), ("b", 1), ("c", 1)),
    "b": (("a", -1), ("b", 1)),
    "c": (("b", -1),),
}


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1][0] == letter[0] and stack[-1][1] == -letter[1]:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def inverse(word):
    return tuple((g, -s) for g, s in reversed(word))


def apply_sigma(word):
    out = []
    for g, sign in word:
        image = SIGMA[g] if sign == 1 else inverse(SIGMA[g])
        out.extend(image)
    return reduce_word(out)


def norm(word):
    first = tuple(word)
    second = apply_sigma(first)
    third = apply_sigma(second)
    return reduce_word(first + second + third)


def enumerate_reduced(max_length):
    yield ()
    for length in range(1, max_length + 1):
        for raw in itertools.product(LETTERS, repeat=length):
            if all(not (raw[i][0] == raw[i + 1][0] and raw[i][1] == -raw[i + 1][1])
                   for i in range(length - 1)):
                yield raw


def encode(word):
    return "".join(g if sign == 1 else g + "^-1" for g, sign in word) or "1"


def main():
    candidates = [w for w in enumerate_reduced(5) if w and norm(w) == ()]

    # A coboundary has the form h^-1 sigma(h), exactly the twisted-conjugacy
    # transform of the identity cocycle under the convention in Stage 337.
    witnesses = {}
    for h in enumerate_reduced(6):
        coboundary = reduce_word(inverse(h) + apply_sigma(h))
        witnesses.setdefault(coboundary, h)

    missing = [w for w in candidates if w not in witnesses]
    assert not missing

    rows = [
        {"cocycle_word": encode(w), "witness_h": encode(witnesses[w]),
         "identity": "h^-1 sigma(h) = cocycle_word in F(a,b,c)"}
        for w in sorted(candidates, key=lambda x: (len(x), x))
    ]
    payload = {
        "stage": 338,
        "status": "bounded_free_group_search_certified_not_a_group_classification",
        "presentation_generators": {"a": "g68", "b": "g665", "c": "g668"},
        "sigma": {
            "a": "a^-1 b c",
            "b": "a^-1 b",
            "c": "b^-1"
        },
        "search": {
            "reduced_cocycle_words_max_length": 5,
            "coboundary_witnesses_max_length": 6,
            "number_of_reduced_cocycle_words": len(candidates),
            "all_found_cocycles_are_free_coboundaries": True,
            "number_without_witness": len(missing)
        },
        "candidates_and_witnesses": rows,
        "proof_scope": [
            "Each listed norm identity is verified by literal free reduction, hence also holds in the quotient group G.",
            "Each listed twisted-conjugacy witness is an exact free-group identity, hence proves that candidate represents the trivial class in the quotient.",
            "The search does not include quotient cocycles whose norm is a nontrivial product of defining relators.",
            "No completeness claim is made for H^1(C3,G), nor for singular-axis conjugacy classes."
        ],
        "next_obligation": "Use the two defining relators and their sigma-translates to control quotient cocycles whose norm is trivial only modulo the normal closure."
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Reduced free-group cocycles through length 5: {len(candidates)}")
    print(f"Missing free coboundary witnesses through length 6: {len(missing)}")
    print("All listed candidates are trivial twisted classes in G: PASS")
    print("Completeness for quotient cocycles: NOT CLAIMED")


if __name__ == "__main__":
    main()
