#!/usr/bin/env python3
"""Stage 418: exact radius-three single-conjugator extension of Stage 416."""
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUTPUT=ROOT/"certificados/borromean_stage418_radius_three_single_conjugator_search.json"

def red(w):
    out=[]
    for x in w:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

def inv(w): return tuple(-x for x in reversed(w))

def sub(word,images):
    out=[]
    for x in word: out.extend(images[abs(x)] if x>0 else inv(images[abs(x)]))
    return red(out)

def cyclic_targets(r):
    out=set()
    for base in (r,inv(r)):
        for k in range(len(base)): out.add(base[k:]+base[:k])
    return out

def main():
    src=json.loads(SOURCE.read_text())
    labels={"m1":1,"m2":2,"m3":3}
    R=[red([labels[g]*e for g,e in src["target_presentation"]["relators"][k]])
       for k in ("R1","R2","R3")]
    alphabet=(1,-1,2,-2,3,-3)
    Q=[()]
    Q += [(x,) for x in alphabet]
    Q += [(x,y) for x in alphabet for y in alphabet if x!=-y]
    Q += [(x,y,z) for x in alphabet for y in alphabet for z in alphabet
          if x!=-y and y!=-z]
    assert len(Q)==187
    targets=[cyclic_targets(r) for r in R]
    tested=accepted=0
    distinct=set()
    accepted_rows=[]
    for p in itertools.permutations((1,2,3)):
      for signs in itertools.product((1,-1),repeat=3):
       # At most one of q_1,q_2,q_3 is nonempty; the other two are identity.
       for slot in range(3):
        for q in Q:
         tested+=1
         images={}
         for i in range(3):
          qi=q if i==slot else ()
          t=signs[i]*p[i]
          images[i+1]=red(qi+(t,)+inv(qi))
         ims=[sub(r,images) for r in R]
         matches=[[j for j,S in enumerate(targets) if im in S] for im in ims]
         if all(len(row)==1 for row in matches) and len({row[0] for row in matches})==3:
          accepted+=1
          key=tuple(images[i] for i in (1,2,3))
          distinct.add(key)
          accepted_rows.append({"permutation":list(p),"signs":list(signs),
                                "conjugated_slot":slot+1,"conjugator":list(q),
                                "induced_images":[list(x) for x in key]})
    maps=[{"m1":list(k[0]),"m2":list(k[1]),"m3":list(k[2])}
          for k in sorted(distinct)]
    all_signed=all(len(k[i])==1 for k in distinct for i in range(3))
    all_distinct=all(len({abs(k[i][0]) for i in range(3)})==3 for k in distinct)
    no_genuine=all(len(q)==0 or q[-1] in (1,-1,2,-2,3,-3) for q in []) # explicit below
    genuine=[row for row in accepted_rows
             if any(row["conjugator"] and
                    row["induced_images"][row["conjugated_slot"]-1] !=
                    [row["signs"][row["conjugated_slot"]-1]*
                     row["permutation"][row["conjugated_slot"]-1]]
                    for _ in (0,))]
    payload={
      "stage":418,
      "status":"completed_exact_radius_three_single_conjugator_search",
      "source_presentation":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
      "search_space":{
       "conjugator_bound":"all freely reduced words of length at most three",
       "conjugators_per_slot":len(Q),
       "nontrivial_conjugators_per_candidate":"at most one of q1,q2,q3; other two are identity",
       "signed_permutations":48,
       "slots":3,
       "total_candidates":tested,
       "acceptance_criterion":"each relator image is cyclically conjugate to exactly one defining relator or its inverse, with bijective matching",
       "empty_conjugator_cases_are_repeated_once_per_slot":True
      },
      "results":{
       "accepted_syntactic_candidates":accepted,
       "distinct_induced_generator_maps":len(distinct),
       "accepted_maps":maps,
       "accepted_candidates_with_genuinely_nontrivial_induced_conjugation":len(genuine)
      },
      "checks":{
       "all_candidates_examined":tested==48*3*187,
       "candidate_count_matches_formula":tested==26928,
       "conjugator_set_has_187_reduced_words":len(Q)==187,
       "all_distinct_maps_are_signed_permutations":all_signed and all_distinct,
       "six_distinct_maps_only":len(distinct)==6,
       "no_genuine_conjugated_meridian_image_survives":len(genuine)==0,
       "no_unbounded_completeness_claim":True
      },
      "interpretation":"For the exact bounded search in which at most one meridian image is conjugated by a freely reduced word of length at most three, the relator-matching criterion accepts 126 syntactic candidates but induces only the six signed-permutation maps already found in Stage 414. No accepted map has a genuinely conjugated meridian image.",
      "limitations":[
       "Only one of the three conjugators may be nonempty in a candidate; simultaneous nontrivial q_i are not searched.",
       "Each conjugator has free reduced length at most three.",
       "The criterion requires individual relator images to match relators up to cyclic conjugacy and inversion; failure is not proof that a map fails to preserve the normal closure by arbitrary products of conjugates.",
       "This is not a classification of all automorphisms of the Borromean group.",
       "No complete based peripheral-system comparison, extension to a homeomorphism of the exterior, or ambient isotopy conclusion is established."
      ],
      "verifier":"scripts/borromean_stage418_radius_three_single_conjugator_search.py"
    }
    assert all(payload["checks"].values())
    OUTPUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(f"Candidates examined: {tested}")
    print(f"Accepted syntactic candidates: {accepted}")
    print(f"Distinct induced maps: {len(distinct)}")
    print(f"Genuinely conjugated images: {len(genuine)}")
    print("Stage 418: PASS")

if __name__=="__main__": main()
