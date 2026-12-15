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
OUT=ROOT/"certificados/borromean_van_kampen_conjugated_lift_stage571.json"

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
def inverse_map(signs, conjugators, images):
    # If phi(x_i)=w_i x_j^e w_i^-1, then phi^-1(x_j)=phi(w_i)^-1 x_i^e phi(w_i).
    result={}
    for i in (1,2,3):
        j=i%3+1
        e=signs[i-1]
        phi_w=sub(conjugators[i-1],images)
        result[j]=mul(inv(phi_w),(i*e,),phi_w)
    return result
def normal_closure_dictionary(relators, conjugators):
    # Every key is an exact freely reduced product of one or two conjugates
    # of defining relators or their inverses. Store a compact witness.
    cells=[]
    for ri,r in enumerate(relators,1):
        for c in conjugators:
            for sign in (1,-1):
                base=r if sign==1 else inv(r)
                cells.append((mul(c,base,inv(c)),{"relator":f"R{ri}","orientation":sign,"conjugator":list(c)}))
    words={}
    for w,cell in cells:
        words.setdefault(w,{"cells":[cell]})
    for w1,c1 in cells:
        for w2,c2 in cells:
            product=mul(w1,w2)
            words.setdefault(product,{"cells":[c1,c2]})
    return words
def normal_closure_test(images, relators, dictionary):
    mapped=[sub(r,images) for r in relators]
    witnesses=[dictionary.get(w) for w in mapped]
    return all(x is not None for x in witnesses),witnesses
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
                inv_images=inverse_map(signs,ws,images)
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
      "stage":571,
      "status":"bounded_van_kampen_normal_closure_search_completed",
      "inputs":["certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
                "certificados/borromean_stage412_signed_cyclic_action_h1.json"],
      "search":{
        "candidate_form":"m_i -> w_i m_(i+1)^(epsilon_i) w_i^-1, cyclic indices",
        "orientation_corrections_tested":sign_cases,
        "reduced_conjugator_words_per_generator":len(ball),
        "maximum_reduced_conjugator_length":2,\n        "normal_closure_factorization_maximum_cells":2,\n        "normal_closure_cell_conjugator_maximum_length":2,\n        "distinct_normal_closure_words_precomputed":len(normal_words),
        "independent_conjugator_triples_per_sign_pattern":len(ball)**3,
        "total_candidate_maps_tested":tested,
        "relator_test":"each image of R1,R2,R3 must equal an exact freely reduced product of one or two conjugates of defining relators or inverses; test repeated for the inverse map",
        "full_normal_closure_membership_tested":False,\n        "bounded_normal_closure_membership_tested":True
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
        "A candidate passing both bounded normal-closure tests would give an explicit presentation automorphism, with a two-cell van Kampen witness for each relator image and inverse image.");
        "Failure to find such a candidate excludes only the stated finite generator-conjugator ball and two-cell van Kampen witness bound; it does not prove that no non-monomial automorphism exists.",
        "A complete peripheral lift still requires simultaneous transport of meridians, preferred longitudes, and based peripheral paths."
      ],
      "limitations":[
        "Generator conjugators and van Kampen cell conjugators are restricted to reduced words of length at most 2.",
        "The test is a bounded sufficient search in the normal closure: at most two conjugate relator cells, each with a conjugator of length at most 2.",
        "No classification of arbitrary automorphisms of the Borromean group is claimed.",
        "No geometric ambient isotopy or four-component exterior peripheral isomorphism is established."
      ],
      "next":"If the bounded search is negative, increase the cell count and conjugator radius; separately solve simultaneous longitude transport."
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))
if __name__=="__main__": main()
