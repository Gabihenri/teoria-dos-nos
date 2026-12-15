#!/usr/bin/env python3
"""Stage 409: reduced two-relator comparison with bounded normal-closure witnesses."""
# CI trigger commit; calculations remain exact in the free group.
import importlib.util,itertools,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"scripts/borromean_stage404_magnus_ideal_degree4.py"
BRAID=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
SEMI=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
REDUNDANCY=ROOT/"certificados/borromean_stage408_redundant_closure_relator.json"
OUT=ROOT/"certificados/borromean_stage409_two_relator_comparison.json"
spec=importlib.util.spec_from_file_location("stage404",SOURCE)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def conjugate(u,w):
    return m.reduce_word(u+w+m.inverse_word(u))
def reduced_conjugators(maxlen=3,n=3):
    out=[()]
    alphabet=tuple(range(1,n+1))+tuple(range(-1,-n-1,-1))
    for d in range(1,maxlen+1):
        for w in itertools.product(alphabet,repeat=d):
            if all(w[i]!=-w[i+1] for i in range(d-1)):
                out.append(w)
    return out
def factors(relators,conjugators):
    out=[]
    for idx,r in enumerate(relators):
        for sign,w in ((1,r),(-1,m.inverse_word(r))):
            for u in conjugators:
                out.append((conjugate(u,w),{"relator_index":idx,"sign":sign,"conjugator":list(u)}))
    return out
def membership_upto_three(target,source_relators,conjugators):
    fs=factors(source_relators,conjugators)
    one={}
    for w,d in fs: one.setdefault(w,d)
    if target in one:
        return {"number_of_conjugate_factors":1,"factors":[one[target]]}
    pairs={}
    for a,da in fs:
        for b,db in fs:
            pairs.setdefault(m.reduce_word(a+b),[da,db])
    if target in pairs:
        return {"number_of_conjugate_factors":2,"factors":pairs[target]}
    for a,da in fs:
        needed=m.reduce_word(m.inverse_word(a)+target)
        if needed in pairs:
            return {"number_of_conjugate_factors":3,"factors":[da,*pairs[needed]]}
    return None
def cyclic_match(a,b):
    for base,sign in ((b,1),(m.inverse_word(b),-1)):
        for k in range(len(base)):
            if m.reduce_word(base[k:]+base[:k])==a:
                return {"cyclic_shift":k,"sign":sign}
    return None
def main():
    braid=json.loads(BRAID.read_text())
    semi_data=json.loads(SEMI.read_text())
    red=json.loads(REDUNDANCY.read_text())
    ids={"x1":1,"x2":2,"x3":3}
    raw=[m.parse_rows(braid["borromean_filling"]["closure_relators"][f"r{i}"],ids) for i in (1,2,3)]
    psi={1:(1,),2:(-2,1),3:(-3,)}
    flip={1:(1,),2:(2,),3:(-3,)}
    transformed=[m.substitute(m.substitute(w,psi),flip) for w in raw]
    # Stage 408 proves the third relator redundant; retain r1,r2.
    candidate=transformed[:2]
    semi=[m.parse_rows(w,{"g68":2,"g665":1,"g668":3})
          for w in semi_data["source_presentation"]["distinct_relators_after_tietze"]]
    c2_witness=conjugate((-1,2),m.inverse_word(semi[1]))
    conjugators=reduced_conjugators(3)
    cand_in_semi=[membership_upto_three(w,semi,conjugators) for w in candidate]
    semi_in_cand=[membership_upto_three(w,candidate,conjugators) for w in semi]
    payload={
      "stage":409,
      "marking":{"semisimplicial_basis":["g665","g68","g668"],
                 "candidate_substitution":"x1->g665, x2->g68^-1*g665, x3->g668^-1, followed by x3->x3^-1"},
      "redundancy_input_verified":red["stage"]==408 and red["third_conjugate_equals_inverse_of_first_two"],
      "candidate_relator_lengths":list(map(len,candidate)),
      "semisimplicial_relator_lengths":list(map(len,semi)),
      "direct_cyclic_matches":[[cyclic_match(a,b) for b in semi] for a in candidate],
      "second_candidate_equals_conjugate_of_inverse_of_second_semisimplicial":c2_witness==candidate[1],
      "second_relator_conjugator":{"word":[-1,2],"identity":"C2 = (g665^-1*g68) * B^-1 * (g665^-1*g68)^-1"},
      "normal_closure_search":{
        "conjugators":len(conjugators),
        "conjugator_bound":"all freely reduced words of length at most 3 in F3",
        "factor_bound":3,
        "candidate_relators_in_semisimplicial_normal_closure":cand_in_semi,
        "semisimplicial_relators_in_candidate_normal_closure":semi_in_cand
      },
      "interpretation":"The redundant third candidate relator is removed. One remaining candidate relator is exactly conjugate to the inverse of one semisimplicial relator. Membership searches for the other relators are bounded to products of at most three conjugates with reduced conjugators of length at most three.",
      "limitations":[
        "Failure to find a witness within these bounds is inconclusive and does not prove non-membership.",
        "The test does not classify all Nielsen transformations or all automorphisms of F3.",
        "No complete equality of normal closures or isomorphism of the two marked groups is claimed unless both inclusion directions are certified.",
        "The geometric identification of the braid-axis candidate with the original geometric peripheral pair remains open."
      ]
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\\n")
    print(json.dumps(payload,indent=2))
if __name__=="__main__": main()
