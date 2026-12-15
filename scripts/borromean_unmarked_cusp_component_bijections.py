#!/usr/bin/env python3
"""Enumerate the unmarked cusp-to-component labelings still allowed by data.

The triangulation has one distinguished 24-triangle knot-strand cusp and
two 4-triangle crossing-circle cusps. Meilhan's encoded diagram has three
Wirtinger components with a verified cyclic C3 symmetry. We enumerate the
raw bijections; this does NOT assert that every bijection is realized by a
marked homeomorphism or isotopy.
"""
from itertools import permutations
from borromean_meilhan_gauss_word import CROSSINGS, GAUSS_WORDS
from borromean_mark_cusp_components import cusp_triangle_components

M = {1: 2, 2: 3, 3: 1}
N = {"m1":"m2","m2":"m3","m3":"m1","n1":"n2","n2":"n3","n3":"n1"}
C = {"C1":"C2","C2":"C3","C3":"C1","C4":"C5","C5":"C6","C6":"C4"}

def rotate_crossing(row):
    cid, component, under_in, under_out, over, epsilon = row
    return (C[cid], M[component], N[under_in], N[under_out], N[over], epsilon)

def rotate_gauss(words):
    return {
        M[component]: tuple((C[cid], kind) for cid, kind in events)
        for component, events in words.items()
    }

def main():
    cusp_components = cusp_triangle_components()
    sizes = sorted(len(group) for group in cusp_components)
    assert sizes == [4, 4, 24]
    strand = next(group for group in cusp_components if len(group) == 24)
    crossing_cusps = [group for group in cusp_components if len(group) == 4]
    assert len(crossing_cusps) == 2

    # Verify the C3 action directly on the data imported from the primary
    # incidence and Gauss-code transcription.
    original = {row[0]: tuple(row) for row in CROSSINGS}
    rotated = [rotate_crossing(row) for row in CROSSINGS]
    assert {row[0]: tuple(row) for row in rotated} == original
    assert rotate_gauss(GAUSS_WORDS) == GAUSS_WORDS
    twice = [rotate_crossing(row) for row in rotated]
    assert {row[0]: tuple(row) for row in twice} == {
        row[0]: tuple(row) for row in CROSSINGS
    }

    # A labeling is a bijection from the three geometric cusp roles to the
    # three named Meilhan components. The role of the 24-triangle cusp can
    # occupy each of the three labels; the two 4-triangle cusps then have
    # two possible assignments to the remaining labels.
    labelings = []
    for perm in permutations((1, 2, 3)):
        labelings.append({
            "knot_strand_cusp_to_component": perm[0],
            "crossing_cusp_A_to_component": perm[1],
            "crossing_cusp_B_to_component": perm[2],
        })
    assert len(labelings) == 6
    assert {x["knot_strand_cusp_to_component"] for x in labelings} == {1,2,3}
    for strand_label in (1,2,3):
        assert sum(x["knot_strand_cusp_to_component"] == strand_label
                   for x in labelings) == 2

    print("Triangulation cusp classes (4,4,24): PASS")
    print("Knot-strand cusp has 24 triangles; crossing-circle cusps have 4 each: PASS")
    print("Meilhan incidence and over/under Gauss data invariant under C3: PASS")
    print("Unmarked cusp-role/component bijections enumerated:", len(labelings))
    print("Possible Meilhan labels for knot-strand cusp: {m1,m2,m3}")
    print("Each possible strand label occurs in two raw bijections: PASS")
    print("Scope: candidate labelings only; no claim that all are realized by marked isotopies.")
    for item in labelings:
        print(item)

if __name__ == "__main__":
    main()
