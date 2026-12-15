#!/usr/bin/env python3
"""Integral certificate for the fifth lower-central quotient of the Borromean group.

The Quillen comparison and the degree-five filtered completion are proved in
Etapa 200 and computed in borromean_g5_grobner_completion.py. This script
independently rechecks the integral candidate lattice certificate from Etapa
196: rank 18 and a unimodular 18x18 minor in the Lyndon basis.
"""
from borromean_g5_candidate_module import (
    bracket, determinant, is_lyndon, rank, standard_bracket
)
from itertools import product


def main():
    x = {i: {(i,): 1} for i in (1, 2, 3)}
    r1 = bracket(x[1], bracket(x[2], x[3]))
    r2 = bracket(x[2], bracket(x[3], x[1]))

    l2 = [
        bracket(x[1], x[2]),
        bracket(x[1], x[3]),
        bracket(x[2], x[3]),
    ]
    s = [bracket(x[j], r) for j in (1, 2, 3) for r in (r1, r2)]
    candidates = [bracket(a, r) for a in l2 for r in (r1, r2)]
    candidates += [
        bracket(x[k], sij)
        for k in (1, 2, 3)
        for sij in s
    ]

    words = [
        w for w in product((1, 2, 3), repeat=5)
        if is_lyndon(w)
    ]
    assert len(words) == 48
    basis = [standard_bracket(w) for w in words]
    word_index = {w: i for i, w in enumerate(words)}

    # Standard Lyndon bracketing is triangular with leading coefficient 1.
    columns = []
    for p in candidates:
        remainder = dict(p)
        coords = []
        for w, b in zip(words, basis):
            coefficient = remainder.get(w, 0)
            coords.append(coefficient)
            for z, c in b.items():
                remainder[z] = remainder.get(z, 0) - coefficient * c
                if not remainder[z]:
                    del remainder[z]
        assert not remainder
        columns.append(coords)

    matrix = [
        [columns[j][i] for j in range(len(columns))]
        for i in range(48)
    ]
    assert len(candidates) == 24
    assert rank(matrix) == 18

    selected_columns = [
        0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14, 15, 16, 17, 22, 23
    ]
    selected_words = [
        (1,1,1,2,3), (1,1,1,3,2), (1,1,2,3,2), (1,1,2,3,3),
        (1,1,3,2,2), (1,1,3,2,3), (1,2,1,2,3), (1,2,1,3,2),
        (1,2,3,1,3), (1,2,3,2,2), (1,2,3,2,3), (1,2,3,3,2),
        (1,2,3,3,3), (1,3,1,3,2), (1,3,2,2,2), (1,3,2,2,3),
        (1,3,2,3,2), (1,3,2,3,3),
    ]
    selected_rows = [word_index[w] for w in selected_words]
    minor = [
        [matrix[i][j] for j in selected_columns]
        for i in selected_rows
    ]
    det = determinant(minor)
    assert det == 1

    print("Integral free-Lie rank in degree five:", len(words))
    print("Candidate columns:", len(candidates))
    print("Candidate rank:", rank(matrix))
    print("Selected 18x18 minor determinant:", det)
    print("Candidate relation lattice is primitive: verified")
    print("Rational quotient dimension:", 48 - 18)
    print("With Quillen comparison and normal-closure lifts,")
    print("Etapa 200 concludes G_5/G_6 is isomorphic to Z^30.")


if __name__ == "__main__":
    main()
