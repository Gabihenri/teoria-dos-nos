#!/usr/bin/env python3
"""AH.7.390: one-step Whitehead orbit intersection audit.

Compares the cyclic-conjugacy classes reachable from each AH.7.387 relator
by one length-preserving Whitehead move (type II), together with arbitrary
signed permutations (type I). This is a bounded local orbit test, not a
decision procedure for Aut(F_n)-orbit equivalence.
"""
import importlib.util
from itertools import permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH387 = _load("verify_stage583cz3ah7_387_rank_three_mixed_surface_graph.py", "ah7390_387")


def inverse_word(word):
    return tuple(-x for x in reversed(word))


def freely_reduce(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def cyclic_reduce(word):
    result = list(freely_reduce(word))
    while len(result) > 1 and result[0] == -result[-1]:
        result.pop()
        result.pop(0)
    return tuple(result)


def cyclic_class(word):
    word = cyclic_reduce(word)
    if not word:
        return ()
    variants = []
    for candidate in (word, inverse_word(word)):
        variants.extend(candidate[i:] + candidate[:i] for i in range(len(candidate)))
    return min(variants)


def type_ii_whitehead(word, multiplier, subset):
    if multiplier not in subset or -multiplier in subset:
        raise ValueError("subset must contain multiplier and exclude its inverse")
    rank = max(abs(x) for x in word)
    image = {}
    for letter in range(-rank, rank + 1):
        if letter == 0:
            continue
        if letter in (multiplier, -multiplier):
            image[letter] = (letter,)
        elif letter in subset and -letter not in subset:
            image[letter] = (letter, multiplier)
        elif letter not in subset and -letter in subset:
            image[letter] = (-multiplier, letter)
        else:
            image[letter] = (letter,)
    for letter in range(1, rank + 1):
        if image[-letter] != inverse_word(image[letter]):
            raise AssertionError("letter images are not inverse-consistent")
    return cyclic_reduce(tuple(y for x in word for y in image[x]))


def _type_ii_neighbors(word):
    rank = max(abs(x) for x in word)
    alphabet = tuple(x for i in range(1, rank + 1) for x in (i, -i))
    output = {}
    checked = 0
    for multiplier in alphabet:
        optional = [x for x in alphabet if x not in (multiplier, -multiplier)]
        for choices in product((False, True), repeat=len(optional)):
            subset = {multiplier}
            subset.update(x for x, chosen in zip(optional, choices) if chosen)
            moved = type_ii_whitehead(word, multiplier, subset)
            checked += 1
            if len(moved) == len(word):
                key = cyclic_class(moved)
                output.setdefault(key, {
                    "kind": "type_II",
                    "multiplier": multiplier,
                    "subset": sorted(subset),
                    "image_word": list(moved),
                })
    return output, checked


def _type_i_neighbors(word):
    rank = max(abs(x) for x in word)
    output = {}
    checked = 0
    for perm in permutations(range(1, rank + 1)):
        for signs in product((-1, 1), repeat=rank):
            def image(letter):
                return signs[abs(letter) - 1] * perm[abs(letter) - 1] * (1 if letter > 0 else -1)
            moved = tuple(image(x) for x in word)
            key = cyclic_class(moved)
            output.setdefault(key, {
                "kind": "type_I_signed_permutation",
                "permutation": list(perm),
                "signs": list(signs),
                "image_word": list(moved),
            })
            checked += 1
    return output, checked


def _word(relator):
    names = sorted({name for name, _ in relator})
    index = {name: i + 1 for i, name in enumerate(names)}
    return tuple(index[name] if exponent == 1 else -index[name] for name, exponent in relator)


def audit_pair():
    result = AH387.verify()["mixed_five_vertex_graph"]
    geometric = _word(result["geometric"]["relators"][0])
    algebraic = _word(result["graph_of_spaces"]["relators"][0])
    assert len(geometric) == len(algebraic) == 12
    assert max(map(abs, geometric)) == max(map(abs, algebraic)) == 6

    geo_ii, geo_ii_count = _type_ii_neighbors(geometric)
    alg_ii, alg_ii_count = _type_ii_neighbors(algebraic)
    geo_i, geo_i_count = _type_i_neighbors(geometric)
    alg_i, alg_i_count = _type_i_neighbors(algebraic)

    geo_all = dict(geo_ii)
    geo_all.update({key: value for key, value in geo_i.items() if key not in geo_all})
    alg_all = dict(alg_ii)
    alg_all.update({key: value for key, value in alg_i.items() if key not in alg_all})
    intersection = sorted(set(geo_all) & set(alg_all))
    witnesses = [{
        "common_cyclic_class": list(key),
        "geometric_move": geo_all[key],
        "graph_of_spaces_move": alg_all[key],
    } for key in intersection]
    return {
        "rank": 6,
        "cyclic_length": 12,
        "type_ii_moves_checked_per_relator": geo_ii_count,
        "type_i_signed_permutations_checked_per_relator": geo_i_count,
        "geometric_distinct_length_preserving_one_step_classes": len(geo_all),
        "graph_of_spaces_distinct_length_preserving_one_step_classes": len(alg_all),
        "common_one_step_classes": len(intersection),
        "one_step_connection_found": bool(intersection),
        "two_move_witnesses": witnesses,
        "interpretation": (
            "A common cyclic-conjugacy class is reached from each relator by "
            "one length-preserving Whitehead move. Reversing the move from the "
            "algebraic relator gives a two-move path between the cyclic classes."
            if intersection else
            "No direct one-step connection was found; this does not exclude longer paths."
        ),
        "scope": "the two concrete cyclic relators generated in AH.7.387",
        "not_proved": [
            "non-equivalence under the full automorphism group",
            "absence of a multi-step Whitehead/Nielsen path",
            "a general orbit-equivalence decision procedure",
        ],
    }


def verify():
    result = audit_pair()
    assert result["type_ii_moves_checked_per_relator"] == 12288
    assert result["type_i_signed_permutations_checked_per_relator"] == 46080
    if result["one_step_connection_found"]:
        assert result["common_one_step_classes"] == len(result["two_move_witnesses"])
        for witness in result["two_move_witnesses"]:
            assert cyclic_class(witness["geometric_move"]["image_word"]) == tuple(witness["common_cyclic_class"])
            assert cyclic_class(witness["graph_of_spaces_move"]["image_word"]) == tuple(witness["common_cyclic_class"])
    return result


if __name__ == "__main__":
    print(verify())
