#!/usr/bin/env python3
"""Stage 580: three-cell van Kampen test for the three pure signed cycles.

Only the three zero-conjugator representatives are tested.  The inverse maps
are exact signed cyclic permutations.  Membership is tested in the finite
set of products of at most three conjugates of R1,R2,R3 and their inverses,
with cell conjugators of reduced length <=2.  This is not the full normal
closure.
"""
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/"certificados"
OUT=CERT/"borromean_stage580_pure_cycles_three_cell_van_kampen.json"
SIGNS=((1,-1,-1),(-1,1,-1),(-1,-1,1))
ALPHABET=(1,-1,2,-2,3,-3)

def red(w):
    out=[]
    for a in w:
        if out and out[-1]==-a: out.pop()
        else: out.append(a)
    return tuple(out)

def inv(w): return tuple(-a for a in reversed(w))
def mul(*ws): return red(tuple(a for w in ws for a in w))
def conjugate(c,w): return mul(c,w,inv(c))
def parse(items):
    idx={"m1":1,"m2":2,"m3":3}
    return red(tuple((1 if e>0 else -1)*idx[g] for g,e in items))
def words_ball(radius):
    out=[()]
    for n in range(1,radius+1):
        for w in itertools.product(ALPHABET,repeat=n):
            if all(w[i]!=-w[i+1] for i in range(n-1)):
                out.append(w)
    return out
def substitute(w,images):
    return red(tuple(a for letter in w for a in
        (images[abs(letter)] if letter>0 else inv(images[abs(letter)]))))
def pure_images(signs):
    return {i:((i%3+1)*signs[i-1],) for i in (1,2,3)}
def inverse_pure_images(signs):
    # phi(m_i)=m_(i+1)^eps_i, hence phi^-1(m_(i+1))=m_i^eps_i.
    out={}
    for i in (1,2,3):
        j=i%3+1
        out[j]=(i*signs[i-1],)
    return out

def build_dictionary(relators, radius):
    conjugators=words_ball(radius)
    cells=[]
    for ri,r in enumerate(relators,1):
        for c in conjugators:
            for orientation in (1,-1):
                base=r if orientation==1 else inv(r)
                w=conjugate(c,base)
                cells.append((w,{"relator":f"R{ri}","orientation":orientation,
                                 "conjugator":list(c)}))
    one={}
    for w,meta in cells:
        one.setdefault(w,[meta])
    two=dict(one)
    for w1,m1 in cells:
        for w2,m2 in cells:
            two.setdefault(mul(w1,w2),[m1,m2])
    return cells,one,two

def membership_three(word,cells,one,two):
    if word in one:
        return one[word]
    if word in two:
        return two[word]
    # If W=C1*C2*C3, then C1^-1*W belongs to the <=2-cell dictionary.
    for cell,meta in cells:
        remainder=mul(inv(cell),word)
        witness=two.get(remainder)
        if witness is not None:
            return [meta,*witness]
    return None

def main():
    data=json.loads((CERT/"borromean_stage329_explicit_wirtinger_isomorphism.json").read_text())
    relators=[parse(data["target_presentation"]["relators"][f"R{i}"])
              for i in (1,2,3)]
    radius=2
    cells,one,two=build_dictionary(relators,radius)
    results=[]
    for signs in SIGNS:
        phi=pure_images(signs)
        psi=inverse_pure_images(signs)
        forward=[]
        backward=[]
        for i,r in enumerate(relators,1):
            wf=substitute(r,phi)
            wb=substitute(r,psi)
            forward.append({"relator":f"R{i}","image_length":len(wf),
                "witness":membership_three(wf,cells,one,two)})
            backward.append({"relator":f"R{i}","inverse_image_length":len(wb),
                "witness":membership_three(wb,cells,one,two)})
        fpass=all(x["witness"] is not None for x in forward)
        bpass=all(x["witness"] is not None for x in backward)
        results.append({"signs":list(signs),
            "forward_relators":forward,"inverse_relators":backward,
            "all_forward_relators_pass":fpass,
            "all_inverse_relators_pass":bpass,
            "two_sided_bounded_presentation_test":fpass and bpass})
    total=3
    two_sided=sum(x["two_sided_bounded_presentation_test"] for x in results)
    payload={
      "stage":580,
      "status":"three_cell_bounded_van_kampen_test_completed",
      "input":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
      "candidate_family":"pure signed cyclic permutations m_i -> m_(i+1)^epsilon_i",
      "sign_patterns":[list(s) for s in SIGNS],
      "search":{
        "pure_maps_tested":total,
        "generator_conjugators":"none",
        "cell_conjugator_radius":radius,
        "reduced_cell_conjugators":len(words_ball(radius)),
        "oriented_conjugate_cells":len(cells),
        "distinct_one_cell_words":len(one),
        "distinct_words_in_at_most_two_cell_dictionary":len(two),
        "maximum_cells_per_word":3,
        "membership_algorithm":"Exact free reduction; test <=2-cell dictionary, then split off each possible first cell and test the remainder in the <=2-cell dictionary."
      },
      "summary":{
        "pure_maps_tested":total,
        "maps_passing_all_forward_relators":sum(x["all_forward_relators_pass"] for x in results),
        "maps_passing_all_inverse_relators":sum(x["all_inverse_relators_pass"] for x in results),
        "maps_passing_two_sided_bounded_presentation_test":two_sided,
        "full_normal_closure_decided":False,
        "free_group_automorphism_for_pure_maps":True
      },
      "results":results,
      "limitations":[
        "Only the three pure signed cyclic representatives are tested; no nonempty generator conjugators are included.",
        "Each van Kampen word is limited to a product of at most three conjugates of defining relators or inverses.",
        "Cell conjugators have reduced length at most two.",
        "Membership failure excludes only this finite certificate budget, not the full normal closure.",
        "Passing the relator tests proves a presentation endomorphism only when all relators and inverse images pass; it does not by itself construct an ambient homeomorphism.",
        "No simultaneous based peripheral transport is tested in this stage."
      ],
      "next":"If any pure representative survives, extend its explicit fillings to simultaneous based peripheral meridian-longitude transport; if none survives, increase the cell budget selectively or change the algebraic representation."
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

if __name__=="__main__": main()
