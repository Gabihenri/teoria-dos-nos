#!/usr/bin/env python3
"""Stage 419: simultaneous conjugators with total free-word length at most three.

CI entry point; certificate is regenerated deterministically from the Stage 329 presentation.
"""
import itertools, json
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUTPUT=ROOT/"certificados/borromean_stage419_simultaneous_conjugators_total_length_three.json"
ALPHABET=(1,-1,2,-2,3,-3)

def red(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

def inv(word): return tuple(-x for x in reversed(word))

def substitute(word,images):
    out=[]
    for x in word:
        out.extend(images[abs(x)] if x>0 else inv(images[abs(x)]))
    return red(out)

def cyclic_targets(word):
    targets=set()
    for base in (word,inv(word)):
        for k in range(len(base)):
            targets.add(base[k:]+base[:k])
    return targets

def words_by_length(max_length):
    result={0:[()]}
    for length in range(1,max_length+1):
        result[length]=[
            tuple(xs) for xs in itertools.product(ALPHABET,repeat=length)
            if all(xs[i]!=-xs[i+1] for i in range(length-1))
        ]
    return result

def main():
    source=json.loads(SOURCE.read_text())
    labels={"m1":1,"m2":2,"m3":3}
    relators=[
        red([labels[g]*e for g,e in source["target_presentation"]["relators"][name]])
        for name in ("R1","R2","R3")
    ]
    by_length=words_by_length(3)
    triples=[]
    for lengths in itertools.product(range(4),repeat=3):
        if sum(lengths)<=3:
            for qs in itertools.product(*(by_length[n] for n in lengths)):
                triples.append(qs)
    assert len(by_length[0])==1 and len(by_length[1])==6
    assert len(by_length[2])==30 and len(by_length[3])==150
    assert len(triples)==1963
    targets=[cyclic_targets(r) for r in relators]

    # Cache each possible conjugated signed meridian appearing in this budget.
    conjugated={}
    for target in (1,2,3):
        for sign in (1,-1):
            for n in range(4):
                for q in by_length[n]:
                    conjugated[(target,sign,q)]=red(q+(sign*target,)+inv(q))

    tested=accepted=0
    distinct=set()
    accepted_conjugator_patterns=Counter()
    accepted_maps_with_nontrivial_images=0
    for permutation in itertools.permutations((1,2,3)):
        for signs in itertools.product((1,-1),repeat=3):
            for qs in triples:
                tested+=1
                images={
                    i+1:conjugated[(permutation[i],signs[i],qs[i])]
                    for i in range(3)
                }
                relator_images=[substitute(r,images) for r in relators]
                matches=[
                    [j for j,target in enumerate(targets) if image in target]
                    for image in relator_images
                ]
                if all(len(row)==1 for row in matches) and len({row[0] for row in matches})==3:
                    accepted+=1
                    key=tuple(images[i] for i in (1,2,3))
                    distinct.add(key)
                    accepted_conjugator_patterns[sum(bool(q) for q in qs)]+=1
                    if any(len(images[i])!=1 for i in (1,2,3)):
                        accepted_maps_with_nontrivial_images+=1

    maps=[
        {"m1":list(k[0]),"m2":list(k[1]),"m3":list(k[2])}
        for k in sorted(distinct)
    ]
    signed_permutation_only=all(
        len(k[0])==len(k[1])==len(k[2])==1 and
        len({abs(k[i][0]) for i in range(3)})==3
        for k in distinct
    )
    payload={
      "stage":419,
      "status":"completed_exact_simultaneous_conjugator_search_total_length_three",
      "source_presentation":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
      "search_space":{
        "conjugator_rule":"q1,q2,q3 all independently freely reduced; sum of their free lengths at most three",
        "free_word_counts_by_length":{str(k):len(v) for k,v in by_length.items()},
        "conjugator_triples":len(triples),
        "signed_permutations":48,
        "total_candidates":tested,
        "formula":"48 times 1963",
        "acceptance_criterion":"each relator image is cyclically conjugate to exactly one defining relator or its inverse, with bijective matching"
      },
      "results":{
        "accepted_syntactic_candidates":accepted,
        "distinct_induced_generator_maps":len(distinct),
        "accepted_candidates_by_number_of_nonempty_conjugators":{
          str(k):accepted_conjugator_patterns[k] for k in range(4)
        },
        "distinct_maps_with_at_least_one_non_singleton_meridian_image":
          sum(1 for k in distinct if any(len(k[i])!=1 for i in range(3))),
        "accepted_maps":maps
      },
      "checks":{
        "all_candidates_examined":tested==48*1963,
        "candidate_count_matches_formula":tested==94224,
        "conjugator_triple_count_correct":len(triples)==1963,
        "free_word_counts_correct":[len(by_length[k])==v for k,v in {0:1,1:6,2:30,3:150}.items()],
        "all_distinct_maps_are_signed_permutations":signed_permutation_only,
        "no_unbounded_completeness_claim":True
      },
      "interpretation":"Exact bounded computation for all triples of freely reduced conjugators with total length at most three. The numerical outcome is reported without presupposing whether genuinely conjugated meridian images occur.",
      "limitations":[
        "The total conjugator-length budget is three; this is not the independent radius-three cube.",
        "The test checks individual relator images against defining relators up to cyclic conjugacy and inversion, with bijective matching.",
        "Failure of this criterion does not prove failure to preserve the normal closure by arbitrary products of conjugates.",
        "This is not a classification of all automorphisms of the Borromean group.",
        "No complete based peripheral-system comparison or extension to a homeomorphism of the exterior is established."
      ],
      "verifier":"scripts/borromean_stage419_simultaneous_conjugators_total_length_three.py"
    }
    assert all(payload["checks"].values())
    OUTPUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(f"Conjugator triples: {len(triples)}")
    print(f"Candidates examined: {tested}")
    print(f"Accepted syntactic candidates: {accepted}")
    print(f"Distinct induced maps: {len(distinct)}")
    print(f"Distinct maps with non-singleton meridian image: {payload['results']['distinct_maps_with_at_least_one_non_singleton_meridian_image']}")
    print("Stage 419: PASS")

if __name__=="__main__": main()
