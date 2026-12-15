#!/usr/bin/env python3
"""Stage492: certify the cyclic-cut cancellation lemma for literal conjugates."""
from __future__ import annotations
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BETA = (
    (0, 1), (1, 1), (2, -1), (1, 1),
    (0, 1), (0, 1), (2, 1), (1, -1),
    (0, -1), (0, 1), (1, -1), (0, 1),
    (2, 1), (0, 1), (1, 1), (0, -1),
)
N = 4


def free_reduce(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def inverse(word):
    return tuple((i, -sign) for i, sign in reversed(word))


def conjugate_word(gamma, beta):
    return tuple(gamma) + tuple(beta) + inverse(gamma)


def cyclic_cut(word, index):
    return tuple(word[index:]) + tuple(word[:index])


def all_reduced_conjugators(max_length):
    alphabet = [(i, s) for i in range(N - 1) for s in (-1, 1)]
    yield ()
    for length in range(1, max_length + 1):
        for word in itertools.product(alphabet, repeat=length):
            if all(word[k][0] != word[k + 1][0] or word[k][1] != -word[k + 1][1]
                   for k in range(length - 1)):
                yield word


def main():
    total = 0
    lengths = {}
    for gamma in all_reduced_conjugators(4):
        word = conjugate_word(gamma, BETA)
        cut_index = len(gamma)
        recovered = free_reduce(cyclic_cut(word, cut_index))
        assert recovered == free_reduce(BETA)
        # The selected cut is exactly the original beta after free cancellation.
        total += 1
        lengths[len(gamma)] = lengths.get(len(gamma), 0) + 1

    payload = {
        "stage": 492,
        "status": "literal_conjugate_cyclic_cut_lower_bound_verified",
        "lemma": {
            "statement": "For any braid word beta and any word gamma, the cyclic cut after the initial gamma in gamma beta gamma^{-1}, followed by free cancellation, is exactly beta.",
            "identity": "cyclic_cut(gamma beta gamma^{-1}, |gamma|) = beta gamma^{-1} gamma -> free_reduce(beta)",
            "consequence": "The maximum over cyclic cuts of any cut-profile quantity evaluated after free reduction is at least its value on free_reduce(beta)."
        },
        "finite_checks": {
            "strand_count": N,
            "base_word_length": len(BETA),
            "reduced_conjugators_through_length_4": total,
            "conjugators_by_length": {str(k): v for k, v in sorted(lengths.items())},
            "all_selected_cuts_reduce_exactly_to_base_word": True
        },
        "scope_limitations": [
            "Applies to the literal concatenated representative gamma beta gamma^{-1}.",
            "Does not prove that every braid-equivalent spelling of a conjugate has the same maximum cyclic-cut profile.",
            "Does not include Markov stabilization or destabilization.",
            "The inequality applies to a cut-profile quantity; it is not a claim that each individual cut is invariant under braid relations."
        ],
        "verifier": "scripts/borromean_stage492_literal_conjugate_cut_lemma.py"
    }
    out = ROOT / "certificados/borromean_stage492_literal_conjugate_cut_lemma.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
    print("Stage 492: PASS")


if __name__ == "__main__":
    main()
