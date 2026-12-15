#!/usr/bin/env python3
"""Audit whether the current Meilhan data can select the strand cusp label.

The cyclic relabeling m1->m2->m3->m1, n1->n2->n3->n1 acts on the
six crossing incidences and the three over/under Gauss words. If it acts
transitively and preserves the encoded data, none of m1,m2,m3 is selected
without an additional marked map from the triangulation.
"""
from borromean_meilhan_crossing_incidence import CROSSINGS
from borromean_meilhan_gauss_word import GAUSS_WORDS

M={"m1":"m2","m2":"m3","m3":"m1","n1":"n2","n2":"n3","n3":"n1"}
C={"C1":"C2","C2":"C3","C3":"C1","C4":"C5","C5":"C6","C6":"C4"}

def map_crossing(c):
    return {
        "id":C[c["id"]],
        "component":c["component"]%3+1,
        "under_in":M[c["under_in"]],
        "under_out":M[c["under_out"]],
        "over":M[c["over"]],
        "conjugation_epsilon":c["conjugation_epsilon"],
    }

def canonical_crossing(c):
    return (c["id"],c["component"],c["under_in"],c["under_out"],
            c["over"],c["conjugation_epsilon"])

def map_gauss(words):
    result={}
    for old_component,events in words.items():
        number=int(old_component.rsplit("_",1)[1])
        new_component=number%3+1
        result[f"component_{new_component}"]=[
            [C[crossing],kind] for crossing,kind in events
        ]
    return result

def main():
    original={c["id"]:canonical_crossing(c) for c in CROSSINGS}
    assert len(original)==6
    current=list(CROSSINGS)
    for _ in range(3):
        transformed=[map_crossing(c) for c in current]
        transformed_map={c["id"]:canonical_crossing(c) for c in transformed}
        assert transformed_map==original
        current=transformed

    # Check the cyclic action on the complete over/under encounter words.
    mapped=map_gauss(GAUSS_WORDS)
    assert mapped==GAUSS_WORDS

    candidates=("m1","m2","m3")
    orbit=[]
    x="m1"
    for _ in range(3):
        orbit.append(x)
        x=M[x]
    assert tuple(orbit)==candidates

    print("Crossing incidence table invariant under cyclic relabeling: PASS")
    print("All three over/under Gauss words invariant equivariantly: PASS")
    print("Cyclic action has exact order 3 and orbit {m1,m2,m3}: PASS")
    print("Candidate assignments for knot-strand cusp: m1, m2, m3 (all algebraically equivalent)")
    print("Conclusion: current unmarked diagram data cannot select a unique Wirtinger index.")
    print("No impossibility of a marked isotopy is claimed; the missing datum is a component-preserving bridge map.")

if __name__=="__main__":
    main()
