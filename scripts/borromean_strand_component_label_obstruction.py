#!/usr/bin/env python3
"""Audit whether the current Meilhan data can select the strand cusp label.

The cyclic relabeling m1->m2->m3->m1, n1->n2->n3->n1 acts on the
six crossing incidences and the three over/under Gauss words. If it acts
transitively and preserves the encoded data, none of m1,m2,m3 is selected
without an additional marked map from the triangulation.
"""
from borromean_meilhan_gauss_word import CROSSINGS, GAUSS_WORDS

M={"m1":"m2","m2":"m3","m3":"m1","n1":"n2","n2":"n3","n3":"n1"}
C={"C1":"C2","C2":"C3","C3":"C1","C4":"C5","C5":"C6","C6":"C4"}

def canonical(row):
    return tuple(row)

def map_crossing(row):
    cid,component,under_in,under_out,over,epsilon=row
    return (C[cid],component%3+1,M[under_in],M[under_out],M[over],epsilon)

def map_gauss(words):
    return {
        component%3+1:tuple((C[cid],kind) for cid,kind in events)
        for component,events in words.items()
    }

def main():
    original={row[0]:canonical(row) for row in CROSSINGS}
    current=list(CROSSINGS)
    for _ in range(3):
        transformed=[map_crossing(row) for row in current]
        transformed_map={row[0]:canonical(row) for row in transformed}
        assert transformed_map==original
        current=transformed

    assert map_gauss(GAUSS_WORDS)==GAUSS_WORDS
    orbit=[]
    x="m1"
    for _ in range(3):
        orbit.append(x)
        x=M[x]
    assert tuple(orbit)==("m1","m2","m3")

    print("Crossing incidence table invariant under cyclic relabeling: PASS")
    print("All three over/under Gauss words invariant equivariantly: PASS")
    print("Cyclic action has exact order 3 and orbit {m1,m2,m3}: PASS")
    print("Candidate assignments for knot-strand cusp: m1, m2, m3 (all algebraically equivalent)")
    print("Current unmarked diagram data cannot select a unique Wirtinger index.")
    print("This does not prove a marked ambient isotopy cannot be constructed.")

if __name__=="__main__":
    main()
