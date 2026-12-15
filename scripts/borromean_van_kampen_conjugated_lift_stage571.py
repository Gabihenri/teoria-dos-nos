#!/usr/bin/env python3
"""Stage 571: bounded van Kampen normal-closure search for signed C3 lifts.

A positive result is an explicit isomorphism certificate in the searched class.
A negative result excludes only the finite generator-conjugator ball and the
bounded two-cell fillings; it is not a general non-existence theorem.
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

def inv(w):
    return tuple(-x for x in reversed(w))

def mul(*ws):
    return red(tuple(x for w in ws for x in w))

def sub(w, images):
    return red(tuple(x for a in w for x in
                     (images[abs(a)] if a>0 else inv(images[abs(a)]))))

def words_ball(radius=2):
    alphabet=(1,-1,2,-2,3,-3)
    out=[()]
    for n in range(1,radius+1):
        for w in itertools.product(alphabet,repeat=n):
            if all(w[i]!=-w[i+1] for i in range(n-1)):
                out.append(w)
    return out

def conjugated_images(signs, conjugators):
    return {i:mul(conjugators[i-1],((i%3+1)*signs[i-1],),
                  inv(conjugators[i-1])) for i in (1,2,3)}

def inverse_map(signs, conjugators, images):
    # phi(x_i)=w_i x_(i+1)^e w_i^-1 implies
    # phi^-1(x_(i+1))=phi(w_i)^-1 x_i^e phi(w_i).
    result={}
    for i in (1,2,3):
        j=i%3+1
        phi_w=sub(conjugators[i-1],images)
        result[j]=mul(inv(phi_w),(i*signs[i-1],),phi_w)
    return result

def normal_closure_dictionary(relators, conjugators):
    # Exact freely reduced products of one or two conjugates of defining
    # relators or their inverses. Each key carries a van Kampen cell witness.
    cells=[]
    for ri,r in enumerate(relators,1):
        for c in conjugators:
            for sign in (1,-1):
                base=r if sign==1 else inv(r)
                cells.append((mul(c,base,inv(c)),
                              {"relator":f"R{ri}","orientation":sign,
                               "conjugator":list(c)}))
    words={}
    for w,cell in cells:
        words.setdefault(w,{"cells":[cell]})
    for w1,c1 in cells:
        for w2,c2 in cells:
            words.setdefault(mul(w1,w2),{"cells":[c1,c2]})
    return words

def normal_closure_test(images, relators, dictionary):
    mapped=[sub(r,images) for r in relators]
    witnesses=[dictionary.get(w) for w in mapped]
    return all(w is not None for w in witnesses),witnesses

def main():
    src=json.loads(SOURCE.read_text())
    h1=json.loads(H1.read_text())
    labels={"m1":1,"m2":2,"m3":3}
    rels=[red([labels[g]*int(e)
               for g,e in src["target_presentation"]["relators"][f"R{i}"]])
          for i in (1,2,3)]
    assert h1["stage"]==412 and src["stage"]==329

    ball=words_ball(2)
    fillings=normal_closure_dictionary(rels,ball)
    sign_cases=[[1,-1,-1],[-1,1,-1],[-1,-1,1]]
    tested=0
    passing=[]
    passing_count=0
    for signs in sign_cases:
        for ws in itertools.product(ball,repeat=3):
            tested+=1
            images=conjugated_images(signs,ws)
            ok,forward=normal_closure_test(images,rels,fillings)
            if not ok:
                continue
            inverse_images=inverse_map(signs,ws,images)
            inverse_ok,backward=normal_closure_test(inverse_images,rels,fillings)
            if inverse_ok:
                passing_count+=1
                if len(passing)>=10:
                    continue
                passing.append({
                    "signs":signs,
                    "generator_conjugators":[list(w) for w in ws],
                    "forward_relator_fillings":forward,
                    "inverse_relator_fillings":backward
                })

    h1_actions=[
      {"signs":sg,"images_on_H1":[[0,sg[0],0],[0,0,sg[1]],[sg[2],0,0]]}
      for sg in sign_cases
    ]
    payload={
      "stage":571,
      "status":"bounded_van_kampen_normal_closure_search_completed",
      "inputs":[
        "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
        "certificados/borromean_stage412_signed_cyclic_action_h1.json"
      ],
      "search":{
        "candidate_form":"m_i -> w_i m_(i+1)^(epsilon_i) w_i^-1, cyclic indices",
        "orientation_corrections_tested":sign_cases,
        "reduced_generator_conjugator_words_per_meridian":len(ball),
        "maximum_generator_conjugator_length":2,
        "normal_closure_factorization_maximum_cells":2,
        "normal_closure_cell_conjugator_maximum_length":2,
        "distinct_normal_closure_words_precomputed":len(fillings),
        "independent_generator_conjugator_triples_per_sign_pattern":len(ball)**3,
        "total_candidate_maps_tested":tested,
        "relator_test":"each image of R1,R2,R3 must equal an exact freely reduced product of one or two conjugates of defining relators or inverses; the same test is applied to the inverse map",
        "full_normal_closure_membership_tested":False,
        "bounded_normal_closure_membership_tested":True
      },
      "summary":{
        "candidate_maps_tested":tested,
        "candidates_passing_forward_and_inverse_bounded_van_kampen_test":passing_count,
        "h1_action_independent_of_generator_conjugators":True,
        "h1_actions_for_three_corrections":h1_actions
      },
      "certified_candidates":passing,
      "conclusion":[
        "Conjugating the meridian images does not change the induced action on H1.",
        "A passing candidate has explicit one- or two-cell van Kampen fillings for every defining relator and every inverse-image relator.",
        "A negative result excludes only the stated finite generator-conjugator ball and two-cell filling bound; it does not prove that no non-monomial automorphism exists.",
        "A complete peripheral lift still requires simultaneous transport of meridians, preferred longitudes, and based peripheral paths."
      ],
      "limitations":[
        "Generator conjugators and van Kampen cell conjugators are restricted to reduced words of length at most 2.",
        "Only products of at most two conjugates of defining relators are enumerated; the full normal closure is not decided.",
        "No classification of arbitrary automorphisms of the Borromean group is claimed.",
        "No geometric ambient isotopy or four-component exterior peripheral isomorphism is established."
      ],
      "next":"If no candidate passes, increase the number of van Kampen cells and conjugator radius; independently verify simultaneous transport of the three peripheral meridian-longitude pairs."
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

if __name__=="__main__":
    main()
