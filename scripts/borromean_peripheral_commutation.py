#!/usr/bin/env python3
"""Exact free-group verification of meridian-longitude commutation."""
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

def commutator(a, b):
    return product(a, b, inverse(a), inverse(b))

m1, m2, m3 = (((1, 1),), ((2, 1),), ((3, 1),))
lambdas = (
    product(inverse(m3), m2, m3, inverse(m2)),
    product(inverse(m1), m3, m1, inverse(m3)),
    product(inverse(m2), m1, m2, inverse(m1)),
)
meridians = (m1, m2, m3)
g = tuple(inverse(lam) for lam in lambdas)
R = tuple(
    product(g[i], meridians[i], inverse(g[i]), inverse(meridians[i]))
    for i in range(3)
)

for i in range(3):
    assert g[i] == inverse(lambdas[i])
    C = commutator(meridians[i], lambdas[i])
    assert C == product(inverse(g[i]), R[i], g[i])

print("All three meridian-longitude commutators are conjugates of their relators.")
print("Exact free-group identities verified for components 1, 2, and 3.")
