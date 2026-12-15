#!/usr/bin/env python3
"""Stage 442: expand a Wirtinger relator as an explicit product of conjugates.

This is a small, independently replayable van Kampen / normal-closure
certificate. It does not claim that the peripheral mismatch words have
already been filled.
"""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUTPUT=ROOT/"certificados/borromean_stage442_explicit_van_kampen_normal_closure.json"

def red(w):
    out=[]
    for g,s in w:
        if out and out[-1][0]==g and out[-1][1]==-s:
            out.pop()
        else:
            out.append((g,int(s)))
    return out

def inv(w):
    return [(g,-s) for g,s in reversed(w)]

def cat(*words):
    return red([x for w in words for x in w])

def conj(q,w):
    return cat(q,w,inv(q))

def serial(w):
    return [[g,s] for g,s in w]

def main():
    src=json.loads(SOURCE.read_text(encoding="utf-8"))
    rel=src["target_presentation"]["relators"]
    R1=[(g,int(s)) for g,s in rel["R1"]]
    R2=[(g,int(s)) for g,s in rel["R2"]]
    R3=[(g,int(s)) for g,s in rel["R3"]]
    redcert=src["redundant_wirtinger_relator_certificate"]
    U=[(g,int(s)) for g,s in redcert["U"]]
    V=[(g,int(s)) for g,s in redcert["V"]]
    m2inv=[("m2",-1)]
    # Expand P^-1 without leaving a product placeholder:
    # R1 = (U V) R3^-1 (U V)^-1
    #    * (U m2^-1) R2^-1 (U m2^-1)^-1.
    q3=cat(U,V)
    q2=cat(U,m2inv)
    cell3=conj(q3,inv(R3))
    cell2=conj(q2,inv(R2))
    boundary=cat(cell3,cell2)
    assert boundary==R1,{"computed":boundary,"target":R1}
    # Independently replay the compact P identity stored in Stage 329.
    P=cat(conj(m2inv,R2),conj(V,R3))
    assert P==[(g,int(s)) for g,s in redcert["P"]]
    assert cat(U,inv(P),inv(U))==R1
    cells=[
      {"cell_id":"D3","relator":"R3","orientation":-1,"conjugator":serial(q3),
       "boundary_word":serial(cell3)},
      {"cell_id":"D2","relator":"R2","orientation":-1,"conjugator":serial(q2),
       "boundary_word":serial(cell2)}
    ]
    payload={
      "stage":442,"status":"verified_two_cell_normal_closure_certificate",
      "source":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
      "target_relator":"R1","target_boundary_word":serial(R1),
      "factorization":{
        "formula":"R1 = (U V) R3^-1 (U V)^-1 * (U m2^-1) R2^-1 (U m2^-1)^-1",
        "U":serial(U),"V":serial(V),
        "cells":cells,
        "number_of_relator_cells":2,
        "product_boundary_word":serial(boundary),
        "freely_reduced_product_equals_R1":True
      },
      "checks":{
        "stored_P_reconstructed_exactly":True,
        "compact_identity_R1_equals_U_P_inverse_U_inverse":True,
        "expanded_two_conjugates_equal_R1":True,
        "all_cell_labels_are_relators_or_inverses":True
      },
      "interpretation":"This gives an explicit normal-closure / van Kampen factorization of R1 using exactly two 2-cells, one labelled R3^-1 and one labelled R2^-1, with the displayed whisker conjugators. It is an algebraic filling certificate for the redundant defining relator, not yet a filling of any peripheral meridian or longitude mismatch.",
      "limitations":[
        "The certificate concerns the defining relator R1, whose redundancy was already identified in Stage 329; it does not resolve the Stage 439 peripheral word comparisons.",
        "No ambient isotopy or geometric diagram-to-triangulation map is constructed.",
        "The two-cell factorization is a word-level van Kampen certificate; a planar cellulation drawing is not supplied."
      ],
      "verifier":"scripts/borromean_stage442_explicit_van_kampen_normal_closure.py"
    }
    OUTPUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("Stored P identity: PASS")
    print("Expanded R1 product of two conjugates: PASS")
    print("R1 normal-closure area upper bound: 2 cells — PASS")
    print("Stage 442: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload,indent=2,sort_keys=True))
    print("CERTIFICATE_JSON_END")

if __name__=="__main__":
    main()
