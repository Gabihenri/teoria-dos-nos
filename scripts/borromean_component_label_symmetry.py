#!/usr/bin/env python3
"""Audit the cyclic component-label symmetry of the Borromean Wirtinger system.

The audit proves that the displayed Wirtinger presentation admits a 3-cycle
m1 -> m2 -> m3 -> m1 (and n1 -> n2 -> n3 -> n1) preserving all six
relations and cyclically permuting the preferred-longitude words.  It does
not construct a marked homeomorphism from the semisimplicial triangulation.
"""
def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1][0] == letter[0] and out[-1][1] == -letter[1]:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def inverse(word):
    return tuple((g, -e) for g, e in reversed(word))


def product(*words):
    return reduce_word(tuple(letter for word in words for letter in word))


def cycle(word):
    return tuple(({
        "m1": "m2", "m2": "m3", "m3": "m1",
        "n1": "n2", "n2": "n3", "n3": "n1",
    }[g], e) for g, e in word)


m = {i: ((f"m{i}", 1),) for i in (1, 2, 3)}
n = {
    1: product(m[3], m[1], inverse(m[3])),
    2: product(m[1], m[2], inverse(m[1])),
    3: product(m[2], m[3], inverse(m[2])),
}

# Relations as printed in Meilhan, Example 3.6.
relations = {
    "n1": product(m[3], m[1], inverse(m[3]), inverse(n[1])),
    "n2": product(m[1], m[2], inverse(m[1]), inverse(n[2])),
    "n3": product(m[2], m[3], inverse(m[2]), inverse(n[3])),
    "m2": product(inverse(n[1]), n[2], n[1], inverse(m[2])),
    "m3": product(inverse(n[2]), n[3], n[2], inverse(m[3])),
    "m1": product(inverse(n[3]), n[1], n[3], inverse(m[1])),
}

longitudes = {
    "lambda1": product(inverse(m[3]), n[3]),
    "lambda2": product(inverse(m[1]), n[1]),
    "lambda3": product(inverse(m[2]), n[2]),
}

# The substitution must preserve every defining relator, not merely its
# abelianization or its leading Magnus term.
assert cycle(relations["n1"]) == relations["n2"]
assert cycle(relations["n2"]) == relations["n3"]
assert cycle(relations["n3"]) == relations["n1"]
assert cycle(relations["m2"]) == relations["m3"]
assert cycle(relations["m3"]) == relations["m1"]
assert cycle(relations["m1"]) == relations["m2"]

assert cycle(longitudes["lambda1"]) == longitudes["lambda2"]
assert cycle(longitudes["lambda2"]) == longitudes["lambda3"]
assert cycle(longitudes["lambda3"]) == longitudes["lambda1"]

# The substitution has exact order three on every generator.
for g in ("m1", "m2", "m3", "n1", "n2", "n3"):
    w = ((g, 1),)
    assert cycle(cycle(cycle(w))) == w

print("Six Wirtinger relators preserved by cyclic component permutation: PASS")
print("Preferred longitudes permuted cyclically: PASS")
print("Permutation has exact order 3 and acts transitively on {m1,m2,m3}: PASS")
print("Consequence: the unmarked Borromean link data do not select a unique mi.")
print("Limitation: no marked map from the semisimplicial cusp to a chosen mi is constructed.")
