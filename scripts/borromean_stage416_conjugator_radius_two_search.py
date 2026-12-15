#!/usr/bin/env python3
"""Stage 416: bounded conjugator search through free-word length two."""
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUTPUT=ROOT/"certificados/borromean_stage416_conjugator_radius_two_search.json"

def red(w):
    out=[]
    for x in w:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

def inv(w): return tuple(-x for x in reversed(w))

def cyc(a,b):
    if len(a)!=len(b): return False
    for target in (b,inv(b)):
        doubled=target+target
        if a in (doubled[:len(target)] if False else (doubled[k:k+len(target)] for k in range(len(target)))):
            return True
    return False

def sub(word,images):
    out=[]
    for x in word: out.extend(images[abs(x)] if x>0 else inv(images[abs(x)]))
    return red(out)

def main():
    src=json.loads(SOURCE.read_text())
    labels={"m1":1,"m2":2,"m3":3}
    R=[red([labels[g]*e for g,e in src["target_presentation"]["relators"][k]]) for k in ("R1","R2","R3")]
    # All reduced words of length <=2 in the six-letter alphabet.
    Q=[()]
    Q += [(x,) for x in (1,-1,2,-2,3,-3)]
    Q += [(x,y) for x in (1,-1,2,-2,3,-3) for y in (1,-1,2,-2,3,-3) if x!=-y]
    assert len(Q)==37
    # Cache the reduced image of each signed target meridian under each q.
    conjugated={}
    for target in (1,2,3):
        for sign in (1,-1):
            for q in Q:
                conjugated[(target,sign,q)]=red(q+(sign*target,)+inv(q))
    cyclic_targets=[]
    for r in R:
        target_set=set()
        for base in (r,inv(r)):
            for k in range(len(base)):
                target_set.add(base[k:]+base[:k])
        cyclic_targets.append(target_set)
    perms=list(itertools.permutations((1,2,3)))
    tested=0; accepted=0; distinct={}
    pattern_set=set()
    for p in perms:
      for signs in itertools.product((1,-1),repeat=3):
       image_options=[
        [conjugated[(p[i],signs[i],q)] for q in Q] for i in range(3)
       ]
       for a in image_options[0]:
        for b in image_options[1]:
         for cc in image_options[2]:
          tested+=1
          images={1:a,2:b,3:cc}
          ims=[sub(r,images) for r in R]
          matches=[[j for j,target_set in enumerate(cyclic_targets) if im in target_set] for im in ims]
          if all(len(row)==1 for row in matches) and len({row[0] for row in matches})==3:
            accepted+=1
            key=tuple(images[i] for i in (1,2,3))
            distinct[key]=True
            pattern_set.add((p,signs))
    # The bounded search is intentionally descriptive: no expected outcome assumed.
    payload={
      "stage":416,
      "status":"completed_bounded_radius_two_conjugator_search",
      "source_presentation":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
      "search_space":{
       "conjugator_bound":"all reduced words of length at most two in six signed generators",
       "conjugators_per_meridian":len(Q),
       "signed_permutations":48,
       "total_candidates":tested,
       "acceptance_criterion":"each relator image is cyclically conjugate to exactly one defining relator or its inverse, with bijective matching"
      },
      "results":{
       "accepted_syntactic_candidates":accepted,
       "distinct_induced_generator_maps":len(distinct),
       "distinct_signed_permutation_patterns":len(pattern_set),
       "accepted_maps":[{"m1":list(k[0]),"m2":list(k[1]),"m3":list(k[2])} for k in sorted(distinct)]
      },
      "checks":{
       "all_candidates_examined":tested==48*37**3,
       "candidate_count_matches_formula":tested==2431344,
       "all_accepted_maps_are_invertible_signed_permutation_maps":all(
         len(k[0])==len(k[1])==len(k[2])==1 and
         len({abs(k[i][0]) for i in range(3)})==3 for k in distinct
       ),
       "no_unexpected_claim_of_unbounded_completeness":True
      },
      "interpretation":"Exact exhaustive result for the stated radius-two search and relator-matching criterion only. It is not a classification of all automorphisms or all normal-closure-preserving maps.",
      "limitations":[
       "Conjugators are restricted to reduced free words of length at most two.",
       "Failure of the relator-matching criterion is not a proof that a map fails to preserve the normal closure by arbitrary products of conjugates.",
       "No full peripheral longitude comparison or extension to a homeomorphism is established.",
       "No ambient isotopy conclusion for the link pairs follows."
      ],
      "verifier":"scripts/borromean_stage416_conjugator_radius_two_search.py"
    }
    assert payload["checks"]["all_candidates_examined"] and payload["checks"]["candidate_count_matches_formula"]
    assert payload["checks"]["all_accepted_maps_are_invertible_signed_permutation_maps"]
    OUTPUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(f"Candidates examined: {tested}")
    print(f"Accepted syntactic candidates: {accepted}")
    print(f"Distinct induced maps: {len(distinct)}")
    print("Stage 416 radius-two search: PASS")

if __name__=="__main__": main()
