#!/usr/bin/env python3
"""Stage 569: signed cyclic lifts to the Borromean Wirtinger presentation.

Tests all eight signed 3-cycles on the three meridian generators. A signed
permutation induces an automorphism of the presented group only if it maps
the defining relator set bijectively to conjugates of relators (or inverses).
This finite test does not classify arbitrary, non-monomial automorphisms.
"""
from __future__ import annotations
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
STAGE412=ROOT/"certificados/borromean_stage412_signed_cyclic_action_h1.json"
STAGE421=ROOT/"certificados/borromean_stage421_cyclic_peripheral_symmetry.json"
OUT=ROOT/"certificados/borromean_signed_cyclic_wirtinger_lift_stage569.json"

def reduce_word(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

def inverse_word(word):
    return tuple(-x for x in reversed(word))

def substitute(word, images):
    out=[]
    for x in word:
        image=images[abs(x)]
        out.extend(image if x>0 else inverse_word(image))
    return reduce_word(out)

def cyclic_conjugacy_class(word):
    result=set()
    for base in (tuple(word),inverse_word(tuple(word))):
        for k in range(len(base)):
            result.add(base[k:]+base[:k])
    return result

def signed_cycle_images(signs):
    a,b,c=signs
    return {1:(2*a,),2:(3*b,),3:(1*c,)}

def inverse_images(images):
    result={}
    for source,image in images.items():
        target=image[0]
        result[abs(target)]=(source*(1 if target>0 else -1),)
    return result

def action_order_three(signs):
    return signs[0]*signs[1]*signs[2]==1

def match_relators(images, relators):
    mapped=[substitute(r,images) for r in relators]
    classes=[cyclic_conjugacy_class(r) for r in relators]
    matches=[]
    for word in mapped:
        matches.append([j+1 for j,cls in enumerate(classes) if word in cls])
    bijective=all(len(row)==1 for row in matches) and len({row[0] for row in matches})==len(relators)
    return mapped,matches,bijective

def main():
    source=json.loads(SOURCE.read_text(encoding="utf-8"))
    s412=json.loads(STAGE412.read_text(encoding="utf-8"))
    s421=json.loads(STAGE421.read_text(encoding="utf-8"))
    assert source["stage"]==329 and s412["stage"]==412 and s421["stage"]==421
    labels={"m1":1,"m2":2,"m3":3}
    relators=[reduce_word([labels[g]*int(e) for g,e in source["target_presentation"]["relators"][name]])
              for name in ("R1","R2","R3")]
    lambda1=reduce_word([labels[g]*int(e) for g,e in source["peripheral_images"]["preferred_lambda_1"]])
    assert lambda1==(-3,2,3,-2)

    cases=[]
    for signs in itertools.product((-1,1),repeat=3):
        images=signed_cycle_images(signs)
        inverse_map=inverse_images(images)
        mapped,matches,preserves=match_relators(images,relators)
        _,inverse_matches,inverse_preserves=match_relators(inverse_map,relators)
        order3=action_order_three(signs)
        # A single-coordinate basis reversal conjugating the ordinary cycle
        # produces exactly two negative arrows in its signed cycle.
        single_reversal=(sum(s==-1 for s in signs)==2 and order3)
        cases.append({
            "edge_signs_m1_to_m2_m2_to_m3_m3_to_m1":list(signs),
            "generator_images":{f"m{i}":list(images[i]) for i in (1,2,3)},
            "relator_matches":matches,
            "relators_preserved_bijectively":preserves,
            "inverse_relator_matches":inverse_matches,
            "inverse_preserves_relators_bijectively":inverse_preserves,
            "signed_cycle_has_order_three":order3,
            "signed_cycle_has_order_six":not order3,
            "is_single_component_basis_reversal_conjugate":single_reversal,
            "candidate_group_automorphism_certified":preserves and inverse_preserves
        })
    order_three=[x for x in cases if x["signed_cycle_has_order_three"]]
    automorphisms=[x for x in cases if x["candidate_group_automorphism_certified"]]
    corrected=[x for x in cases if x["is_single_component_basis_reversal_conjugate"]]
    assert len(cases)==8 and len(order_three)==4
    assert len(corrected)==3
    assert len(automorphisms)==1
    assert automorphisms[0]["edge_signs_m1_to_m2_m2_to_m3_m3_to_m1"]==[1,1,1]
    assert all(not x["candidate_group_automorphism_certified"] for x in corrected)
    assert all(not x["relators_preserved_bijectively"] for x in corrected)

    payload={
      "stage":569,
      "status":"signed_cyclic_monomial_lift_audit_completed_nontrivial_corrections_fail",
      "inputs":[
        "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
        "certificados/borromean_stage412_signed_cyclic_action_h1.json",
        "certificados/borromean_stage421_cyclic_peripheral_symmetry.json"
      ],
      "presentation":{"generators":["m1","m2","m3"],"relators":["R1","R2","R3"],
                      "equivalence_test":"relator images must match the defining relator set bijectively up to cyclic conjugacy and inversion"},
      "signed_cyclic_maps":cases,
      "summary":{
        "signed_cyclic_maps_tested":8,
        "maps_with_order_three":4,
        "maps_with_order_six":4,
        "maps_preserving_relator_set_bijectively":1,
        "only_certified_map_signs":[1,1,1],
        "single_component_basis_reversal_conjugates_tested":3,
        "single_component_corrections_lift_as_signed_generator_permutations":0
      },
      "conclusion":[
        "The unsigned cycle m1->m2, m2->m3, m3->m1 is a presentation automorphism, agreeing with the Stage 421 algebraic action.",
        "All three signed cycles obtained by conjugating the ordinary cycle with a reversal of exactly one meridian have order three on H1, but none maps the Wirtinger relator set to itself up to cyclic conjugacy/inversion.",
        "Thus the Stage 412 correction does not lift by a simple signed permutation of the Wirtinger generators.",
        "This is not a no-go theorem for arbitrary group automorphisms: generator images involving nontrivial conjugating words or more general words remain untested."
      ],
      "limitations":[
        "Only the eight signed cyclic monomial maps are classified, not all automorphisms of the Borromean group.",
        "Relator preservation establishes an automorphism only for the maps passing both forward and inverse relator-set tests.",
        "The algebraic candidate longitudes for components 2 and 3 from Stage 421 are not independently identified with geometric preferred longitudes.",
        "No based peripheral-path transport, four-component exterior group lift, or equivariant ambient isotopy is established."
      ],
      "next_question":"Can a non-monomial automorphism, with conjugated generator images, realize the H1 sign correction while transporting the full meridian-longitude pairs?",
      "verifier":"scripts/borromean_signed_cyclic_wirtinger_lift_stage569.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("Signed cyclic maps tested: 8")
    print("Order-three signed maps: 4")
    print("Relator-preserving signed cyclic automorphisms: 1 (the unsigned cycle)")
    print("Single-meridian H1 corrections lifting as signed permutations: 0/3")
    print("Stage 569: PASS")

if __name__=="__main__":
    main()

# Re-run against the committed Stage 569 certificate.
