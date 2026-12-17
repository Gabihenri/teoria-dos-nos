#!/usr/bin/env python3
"""AH.7.389: Whitehead length-minimality audit for genus-three relators.

Implements type-II Whitehead automorphisms on cyclically reduced words.
The Whitehead peak-reduction theorem implies that a cyclic word which admits
no length-decreasing Whitehead move is minimal in its Aut(F_n)-orbit.
This does not decide whether two minimal words lie in the same orbit.
"""
import importlib.util
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH387 = _load("verify_stage583cz3ah7_387_rank_three_mixed_surface_graph.py", "ah7389_387")


def inverse_word(word):
    return tuple(-letter for letter in reversed(word))


def freely_reduce(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def cyclic_reduce(word):
    out = list(freely_reduce(word))
    while len(out) > 1 and out[0] == -out[-1]:
        out.pop()
        out.pop(0)
    return tuple(out)


def type_ii_whitehead(word, multiplier, subset):
    """Apply a type-II Whitehead automorphism.

    subset is a set of signed letters containing multiplier and not its inverse.
    The multiplier and its inverse are fixed; other letters are mapped by the
    standard Whitehead formula, and inverse letters by inverse images.
    """
    if multiplier not in subset or -multiplier in subset:
        raise ValueError("Whitehead subset must contain a and exclude a^-1")
    image = {}
    alphabet_rank = max(max(abs(x) for x in subset), max(abs(x) for x in word))\n    for letter in range(-alphabet_rank, alphabet_rank + 1):
        if letter == 0:
            continue
        if letter == multiplier or letter == -multiplier:
            image[letter] = (letter,)
        elif letter in subset and -letter not in subset:
            image[letter] = (letter, multiplier)
        elif letter not in subset and -letter in subset:
            image[letter] = (-multiplier, letter)
        else:
            image[letter] = (letter,)
    # Explicitly enforce inverse consistency (also documents the convention).
    for letter in list(image):
        if -letter in image and image[-letter] != inverse_word(image[letter]):
            raise AssertionError("type-II letter images are not inverse-consistent")
    expanded = []
    for letter in word:
        if letter not in image:
            raise ValueError("word uses a letter outside the declared rank")
        expanded.extend(image[letter])
    return cyclic_reduce(expanded)


def type_ii_profiles(word, rank):
    alphabet = tuple(x for i in range(1, rank + 1) for x in (i, -i))
    profiles = []
    for multiplier in alphabet:
        optional = [x for x in alphabet if x not in (multiplier, -multiplier)]
        for choices in product((False, True), repeat=len(optional)):
            subset = {multiplier}
            subset.update(x for x, chosen in zip(optional, choices) if chosen)
            moved = type_ii_whitehead(word, multiplier, subset)
            profiles.append({
                "multiplier": multiplier,
                "subset": sorted(subset, key=lambda x: (abs(x), x < 0)),
                "length": len(moved),
                "word": moved,
            })
    return profiles


def _letters(relator):
    names = sorted({name for name, _ in relator})
    index = {name: i + 1 for i, name in enumerate(names)}
    return tuple(index[name] if exponent == 1 else -index[name]
                 for name, exponent in relator), names


def audit_word(relator):
    word, names = _letters(relator)
    reduced = cyclic_reduce(word)
    if reduced != word:
        raise AssertionError("input relator must already be cyclically reduced")
    profiles = type_ii_profiles(reduced, len(names))
    minimum = min(item["length"] for item in profiles)
    decreases = [item for item in profiles if item["length"] < len(reduced)]
    return {
        "rank": len(names),
        "cyclic_length": len(reduced),
        "type_ii_moves_checked": len(profiles),
        "minimum_length_after_one_type_ii_move": minimum,
        "decreasing_moves": len(decreases),
        "minimality_certificate": not decreases,
        "letter_names": names,
    }


def verify():
    data = AH387.verify()["mixed_five_vertex_graph"]
    geometric = audit_word(data["geometric"]["relators"][0])
    algebraic = audit_word(data["graph_of_spaces"]["relators"][0])
    assert geometric["rank"] == algebraic["rank"] == 6
    assert geometric["cyclic_length"] == algebraic["cyclic_length"] == 12
    assert geometric["type_ii_moves_checked"] == 12288
    assert algebraic["type_ii_moves_checked"] == 12288
    assert geometric["minimality_certificate"]
    assert algebraic["minimality_certificate"]
    return {
        "geometric_relator": geometric,
        "graph_of_spaces_relator": algebraic,
        "both_whitehead_minimal": True,
        "interpretation": (
            "Neither genus-three relator admits a single length-decreasing "
            "type-II Whitehead automorphism. By Whitehead's theorem, each is "
            "length-minimal in its own Aut(F_6) orbit."
        ),
        "unresolved": (
            "Minimality does not prove that the two words are in the same "
            "Aut(F_6) orbit. A length-preserving orbit search or explicit "
            "automorphism certificate is still required."
        ),
        "scope": "the two concrete cyclic words from AH.7.387",
    }


if __name__ == "__main__":
    print(verify())
