#!/usr/bin/env python3
"""Stage 407: exact relator comparison and bounded normal-closure witnesses."""
import importlib.util, itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"scripts/borromean_stage404_magnus_ideal_degree4.py"
OUT=ROOT/"certificados/borromean_stage407_full_relator_normal_closure.json"
spec=importlib.util.spec_from_file_location("stage404",SOURCE)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def conjugate(u,w):
    return m.reduce_word(u+w+m.inverse_word(u))

def words_upto(length,n=3):
    out=[()]
    for d in range(1,length+1):
        out.extend(itertools.product([*range(1,n+1),*range(-1,-n-1,-1)],repeat=d))
    return out

def cyclic_match(a,b):
    for base,sign in ((b,1),(m.inverse_word(b),-1)):
        for k in range(len(base)):
            rot=base[k:]+base[:k]
            if m.reduce_word(rot)==a:
                return {"sign":sign,"cyclic_shift":k}
    return None

def factors(relators,conjugators):
    out=[]
    for idx,r in enumerate(relators):
        for sign,w in ((1,r),(-1,m.inverse_word(r))):
            for u in conjugators:
                out.append((conjugate(u,w),{"relator_index":idx,"sign":sign,"conjugator":list(u)}))
    return out

def membership_witness(target,source_relators,conjugators):
    fs=factors(source_relators,conjugators)
    one={}
    for w,desc in fs:
        one.setdefault(w,desc)
    if target in one:
        return {"number_of_conjugate_factors":1,"factors":[one[target]]}
    pairs={}
    for a,da in fs:
        for b,db in fs:
            pairs.setdefault(m.reduce_word(a+b),[da,db])
    if target in pairs:
        return {"number_of_conjugate_factors":2,"factors":pairs[target]}
    # target = a * (b*c); solve b*c = a^-1 * target.
    for a,da in fs:
        needed=m.reduce_word(m.inverse_word(a)+target)
        if needed in pairs:
            return {"number_of_conjugate_factors":3,"factors":[da,*pairs[needed]]}
    # target = (a*b) * (c*d); solve c*d = (a*b)^-1 * target.
    for ab,dab in pairs.items():
        needed=m.reduce_word(m.inverse_word(ab)+target)
        if needed in pairs:
            return {"number_of_conjugate_factors":4,"factors":[*dab,*pairs[needed]]}
    return None

def main():
    t=json.loads(m.T.read_text())
    b=json.loads(m.BRAID.read_text())
    psi={1:(1,),2:(-2,1),3:(-3,)}
    raw={i:m.parse_rows(b["borromean_filling"]["closure_relators"][f"r{i}"],
                        {"x1":1,"x2":2,"x3":3}) for i in (1,2,3)}
    candidate=[m.substitute(m.substitute(raw[i],psi),{1:(1,),2:(2,),3:(-3,)}) for i in (1,2,3)]
    semi=[m.parse_rows(r,{"g68":2,"g665":1,"g668":3})
          for r in t["source_presentation"]["distinct_relators_after_tietze"]]
    direct=[[cyclic_match(w,v) for v in semi] for w in candidate]
    conjugators=words_upto(2)
    candidate_in_semi=[membership_witness(w,semi,conjugators) for w in candidate]
    semi_in_candidate=[membership_witness(w,candidate,conjugators) for w in semi]
    payload={
      "stage":407,
      "basis":{"g665":1,"g68":2,"g668":3},
      "candidate_generator_change":{"x1":"x1","x2":"x2","x3":"x3^-1"},
      "candidate_relator_lengths_after_change":[len(w) for w in candidate],
      "semisimplicial_relator_lengths":[len(w) for w in semi],
      "direct_cyclic_conjugacy_matrix":direct,
      "conjugators_searched":"all reduced words in three generators of length at most 2",
      "conjugator_count":len(conjugators),
      "normal_closure_search":"each target tested against products of one, two, three, or four conjugates of source relators or their inverses",
      "candidate_relators_in_semisimplicial_normal_closure":candidate_in_semi,
      "semisimplicial_relators_in_candidate_normal_closure":semi_in_candidate,
      "candidate_membership_count":sum(x is not None for x in candidate_in_semi),
      "semisimplicial_membership_count":sum(x is not None for x in semi_in_candidate),
      "maximum_conjugate_factors_searched":4,
      "bounded_search_complete_for_stated_bounds":True,
      "interpretation":"A positive witness proves the stated normal-closure membership exactly. A missing witness means only that this bounded search did not find one; it does not prove non-membership. Equality of the full normal closures, and hence an isomorphism of the presented groups under this marking, follows only if both inclusion lists are completely certified.",
      "limitations":[
        "This is a finite search, not a decision procedure for normal-closure membership.",
        "Only products of at most four conjugates are searched.",
        "Conjugators have reduced length at most two.",
        "The braid-axis candidate's geometric identification with the original link pair remains a separate issue."
      ]
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\\n")
    print(json.dumps(payload,indent=2))
if __name__=="__main__": main()
