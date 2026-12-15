#!/usr/bin/env python3
"""Stage 570: bounded non-monomial (conjugated-meridian) C3 lift audit.

This is a deliberately finite search. A negative result is not a classification
of Aut(G): it only excludes candidates in the stated conjugator ball and the
strict relator-conjugacy certificate criterion.
"""
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
H1=ROOT/"certificados/borromean_stage412_signed_cyclic_action_h1.json"
OUT=ROOT/"certificados/borromean_conjugated_meridian_lift_stage570.json"

def red(w):
    z=[]
    for x in w:
        if z and z[-1]==-x: z.pop()
        else: z.append(x)
    return tuple(z)
def inv(w): return tuple(-x for x in reversed(w))
def mul(*ws): return red(tuple(x for w in ws for x in w))
def sub(w, images):
    return red(tuple(x for a in w for x in (images[abs(a)] if a>0 else inv(images[abs(a)]))))
def cyc_class(w):
    out=set()
    for b in (tuple(w),inv(w)):
        out.update(b[k:]+b[:k] for k in range(len(b)))
    return out
def words_ball(radius=2):
    alphabet=(1,-1,2,-2,3,-3)
    out=[()]
    for n in range(1,radius+1):
        for w in itertools.product(alphabet,repeat=n):
            if all(w[i]!=-w[i+1] for i in range(n-1)):
                out.append(w)
    return out
def conjugated_images(signs, conjugators):
    # m1 -> w1 m2^s1 w1^-1; m2 -> w2 m3^s2 w2^-1; m3 -> w3 m1^s3 w3^-1
    return {i:mul(conjugators[i-1],((i%3+1)*signs[i-1],),inv(conjugators[i-1])) for i in (1,2,3)}
def inverse_map(images):
    # If phi(x_i)=w_i x_j^e w_i^-1, then phi^-1(x_j)=phi(w_i)^-1 x_i^e phi(w_i).
    result={}
    for i in (1,2,3):
        image=images[i]
        j=abs(image[len(image)//2]) if False else None
        # Recover the central signed letter by stripping the known conjugator
        # is unnecessary: search map images are stored in this exact shape.
        # The unique letter with nonzero exponent sum identifies j and e.
        sums=[sum(1 if x==k else -1 if x==-k else 0 for x in image) for k in (1,2,3)]
        j=next(k for k,v in enumerate(sums,1) if v)
        e=sums[j-1]
        # image = w x_j^e w^-1; derive w as the prefix before x_j^e
        pos=next(p for p,x in enumerate(image) if abs(x)==j)
        w=image[:pos]
        phi_w=sub(w,images)
        result[j]=mul(inv(phi_w),(i*e,),phi_w)
    return result
def relator_bijection(images, relators):
    mapped=[sub(r,images) for r in relators]
    classes=[cyc_class(r) for r in relators]
    matches=[[k+1 for k,c in enumerate(classes) if w in c] for w in mapped]
    ok=all(len(row)==1 for row in matches) and len({row[0] for row in matches})==len(relators)
    return ok,matches
def exponent_vector(w):
    return [sum(1 if x==k else -1 if x==-k else 0 for x in w) for k in (1,2,3)]
def main():
    src=json.loads(SOURCE.read_text())
    h1=json.loads(H1.read_text())
    labels={"m1":1,"m2":2,"m3":3}
    rels=[red([labels[g]*int(e) for g,e in src["target_presentation"]["relators"][f"R{i}"]]) for i in (1,2,3)]
    assert h1["stage"]==412 and src["stage"]==329
    ball=words_ball(2)
    sign_cases=[[1,-1,-1],[-1,1,-1],[-1,-1,1]]
    tested=0
    forward_pass=[]
    examples=[]
    # The search is exhaustive for independent conjugators in the reduced
    # free-group ball of radius 2 (37 words per meridian).
    for signs in sign_cases:
        for ws in itertools.product(ball,repeat=3):
            tested+=1
            images=conjugated_images(signs,ws)
            ok,match=relator_bijection(images,rels)
            if ok:
                inv_images=inverse_map(images)
                inv_ok,inv_match=relator_bijection(inv_images,rels)
                if inv_ok:
                    forward_pass.append({"signs":signs,"conjugators":[list(w) for w in ws],
                                         "relator_matches":match,"inverse_relator_matches":inv_match})
                    if len(examples)<10: examples.append(forward_pass[-1])
    # Conjugation is invisible in abelianization. All searched maps induce
    # exactly the corresponding signed 3-cycle on H1, regardless of w_i.
    expected=[]
    for signs in sign_cases:
        expected.append({"signs":signs,"images_on_H1":[[0,signs[0],0],[0,0,signs[1]],[signs[2],0,0]]})
    payload={
      "stage":570,
      "status":"bounded_conjugated_meridian_search_completed",
      "inputs":["certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
                "certificados/borromean_stage412_signed_cyclic_action_h1.json"],
      "search":{
        "candidate_form":"m_i -> w_i m_(i+1)^(epsilon_i) w_i^-1, cyclic indices",
        "orientation_corrections_tested":sign_cases,
        "reduced_conjugator_words_per_generator":len(ball),
        "maximum_reduced_conjugator_length":2,
        "independent_conjugator_triples_per_sign_pattern":len(ball)**3,
        "total_candidate_maps_tested":tested,
        "relator_test":"images of R1,R2,R3 must match the defining relator set bijectively up to cyclic conjugacy or inversion; inverse map tested as well",
        "full_normal_closure_membership_tested":False
      },
      "summary":{
        "candidate_maps_tested":tested,
        "candidates_passing_forward_and_inverse_strict_relator_test":len(forward_pass),
        "h1_action_independent_of_conjugators":True,
        "h1_matrices_for_three_corrections":expected
      },
      "certified_candidates":examples,
      "conclusion":[
        "Every conjugated-meridian candidate in this search has the same H1 action as its signed cyclic pattern; conjugating words cannot alter the abelianization.",
        "A candidate passing both strict relator tests would give an explicit presentation automorphism in this search class.",
        "Failure to find such a candidate excludes only this finite conjugator ball under the strict relator-conjugacy criterion; it does not prove that no non-monomial automorphism exists.",
        "A complete peripheral lift still requires simultaneous transport of meridians, preferred longitudes, and based peripheral paths."
      ],
      "limitations":[
        "Conjugators are restricted to reduced words of length at most 2.",
        "The test is stricter than normal-closure membership: relator images must individually be conjugate to defining relators or inverses.",
        "No classification of arbitrary automorphisms of the Borromean group is claimed.",
        "No geometric ambient isotopy or four-component exterior peripheral isomorphism is established."
      ],
      "next":"If the bounded search is negative, enlarge the conjugator radius and replace the strict relator test by explicit van Kampen normal-closure certificates; separately solve simultaneous longitude transport."
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))
if __name__=="__main__": main()
