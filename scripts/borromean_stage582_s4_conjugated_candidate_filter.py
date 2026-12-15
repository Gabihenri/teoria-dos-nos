#!/usr/bin/env python3
"""Stage 582: S4 witness filter for bounded conjugated cyclic candidates.

For each signed cyclic pattern and each triple of reduced generator
conjugators of length <=2, evaluate the images of the three Wirtinger
relators in one explicit S4 representation that kills the original relators.
A nonidentity image rigorously proves that the candidate does not descend.
Survivors are only candidates not separated by this selected representation.
"""
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/"certificados"
OUT=CERT/"borromean_stage582_s4_conjugated_candidate_filter_full.json"
SIGNS=((1,-1,-1),(-1,1,-1),(-1,-1,1))
ID=(0,1,2,3)
ALPHABET=(1,-1,2,-2,3,-3)

def compose(a,b):
    return tuple(a[b[i]] for i in range(4))
def invp(p):
    return tuple(p.index(i) for i in range(4))
def eval_word(word,images):
    value=ID
    for letter in word:
        g=images[abs(letter)]
        if letter<0: g=invp(g)
        value=compose(value,g)
    return value
def parse(items):
    return tuple((1 if e>0 else -1)*int(g[1:]) for g,e in items)
def red(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)
def words_ball(radius):
    out=[()]
    for n in range(1,radius+1):
        for w in itertools.product(ALPHABET,repeat=n):
            if all(w[i]!=-w[i+1] for i in range(n-1)):
                out.append(w)
    return out
def conjugate(c,w):
    return red(tuple(c)+tuple(w)+tuple(-x for x in reversed(c)))

def main():
    base=json.loads((CERT/"borromean_stage329_explicit_wirtinger_isomorphism.json").read_text())
    stage581=json.loads((CERT/"borromean_stage581_s4_finite_quotient_obstruction.json").read_text())
    rels=[parse(base["target_presentation"]["relators"][f"R{i}"]) for i in (1,2,3)]
    conjugators=words_ball(2)
    assert len(conjugators)==37
    per_sign=[]
    total_tested=0
    total_survivors=0
    for k,signs in enumerate(SIGNS):
        witness=stage581["results"][k]["tests"][0]["witness"]
        assignment={i+1:tuple(witness["meridian_images"][i]) for i in range(3)}
        assert all(eval_word(r,assignment)==ID for r in rels)
        # Cache rho(w_i m_(i+1)^eps w_i^-1) for each generator, sign and w_i.
        cache={}
        for i in (1,2,3):
            j=i%3+1
            for eps in (-1,1):
                for w in conjugators:
                    word=conjugate(w,(j*eps,))
                    cache[(i,eps,w)]=eval_word(word,assignment)
        tested=0
        survivors=[]
        rejected_by_relator=[0,0,0]
        rejected_any=0
        first_rejection=None
        for ws in itertools.product(conjugators,repeat=3):
            tested+=1
            images={i:cache[(i,signs[i-1],ws[i-1])] for i in (1,2,3)}
            values=[eval_word(r,images) for r in rels]
            failed=[i for i,v in enumerate(values) if v!=ID]
            if failed:
                rejected_any+=1
                for i in failed: rejected_by_relator[i]+=1
                if first_rejection is None:
                    first_rejection={"generator_conjugators":[list(w) for w in ws],
                      "nontrivial_relator_images":[{"relator":f"R{i+1}","permutation":list(values[i])} for i in failed]}
            else:
                survivors.append([list(w) for w in ws])
        total_tested+=tested
        total_survivors+=len(survivors)
        per_sign.append({
          "signs":list(signs),
          "witness_meridian_images":[list(p) for p in witness["meridian_images"]],
          "candidate_maps_tested":tested,
          "candidates_rejected_by_at_least_one_relator":rejected_any,
          "candidates_not_separated_by_selected_representation":len(survivors),
          "rejections_by_relator_nonexclusive":{f"R{i+1}":rejected_by_relator[i] for i in range(3)},
          "first_rejection_certificate":first_rejection,
          "survivor_generator_conjugators":survivors
        })
    payload={
      "stage":582,
      "status":"bounded_conjugated_maps_filtered_by_explicit_S4_quotients",
      "inputs":[
        "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
        "certificados/borromean_stage581_s4_finite_quotient_obstruction.json"
      ],
      "candidate_family":"m_i -> w_i*m_(i+1)^epsilon_i*w_i^-1",
      "search":{
        "sign_patterns":[list(s) for s in SIGNS],
        "generator_conjugator_radius":2,
        "reduced_conjugators_per_generator":len(conjugators),
        "candidate_maps_per_sign_pattern":len(conjugators)**3,
        "total_candidate_maps":3*len(conjugators)**3,
        "quotient":"S4",
        "representations_used":3,
        "one_valid_nonabelian_representation_per_sign_pattern":True,
        "criterion":"A candidate is rejected if any defining relator has nonidentity image under the selected representation. Such a candidate cannot descend to the presented group."
      },
      "summary":{
        "candidate_maps_tested":total_tested,
        "candidates_rejected":total_tested-total_survivors,
        "candidates_not_separated_by_selected_representations":total_survivors,
        "full_S4_representation_family_tested_for_survivors":False,
        "descent_proved_for_survivors":False
      },
      "per_sign_pattern":per_sign,
      "limitations":[
        "Only one explicit valid S4 representation is used for each sign pattern; survivors may be separated by another S4 representation.",
        "Survival means only that this necessary finite-quotient test did not reject the candidate.",
        "No proof of free-group automorphism, endomorphism, or automorphism is inferred for survivors.",
        "No inverse-map or peripheral-pair transport test is performed.",
        "Generator conjugators are restricted to reduced length at most two."
      ],
      "next":"Apply the remaining valid S4 representations to the survivor set; only candidates surviving the complete S4 family should proceed to stronger quotient and van Kampen tests."
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

if __name__=="__main__": main()
