#!/usr/bin/env python3
"""Stage 444: extend peripheral conjugacy search and test based torus commutators."""
import json
from pathlib import Path
from itertools import product
ROOT=Path(__file__).resolve().parents[1]
ALPH=("m1","m1^-1","m2","m2^-1","m3","m3^-1")
MAXLEN=6

def letter(x): return (x[:-3],-1) if x.endswith("^-1") else (x,1)
def inv(w): return [(g,-s) for g,s in reversed(w)]
def red(w):
    out=[]
    for x in w:
        x=tuple(x)
        if out and out[-1][0]==x[0] and out[-1][1]==-x[1]: out.pop()
        else: out.append(x)
    return out
def cat(*ws): return red([x for w in ws for x in w])
def rotations(w): return [w[i:]+w[:i] for i in range(len(w))]
def rules_for(relators):
    rules={}
    for ri,r in enumerate(relators):
        for oriented in (r,inv(r)):
            for cyc in rotations(oriented):
                for n in range(6,len(cyc)+1):
                    pat=tuple(cyc[:n]); rep=tuple(inv(cyc[n:]))
                    rules.setdefault(pat,(rep,ri,n))
    out={}
    for p,v in rules.items(): out.setdefault(p[0],[]).append((p,*v))
    for k in out: out[k].sort(key=lambda x:(-len(x[0]),x[0]))
    return out
def dehn_reduce(word,rules):
    w=red(word); trace=[]
    while True:
        changed=False
        for i in range(len(w)):
            for pat,rep,ri,n in rules.get(w[i][0],[]):
                if tuple(w[i:i+len(pat)])==pat:
                    old=w[i:i+len(pat)]
                    w=red(w[:i]+list(rep)+w[i+len(pat):])
                    trace.append({"position":i,"relator_index":ri+1,"matched_length":n,
                                  "matched":[list(x) for x in old],
                                  "replacement":[list(x) for x in rep]})
                    changed=True; break
            if changed: break
        if not changed: return w,trace
def words_upto(maxlen):
    yield []
    for n in range(1,maxlen+1):
        for seq in product(ALPH,repeat=n):
            w=[letter(x) for x in seq]
            if all(not(w[i][0]==w[i-1][0] and w[i][1]==-w[i-1][1]) for i in range(1,n)):
                yield w
def find_conjugator(word,target,rules,maxlen):
    tested=0
    wi=inv(word)
    for q in words_upto(maxlen):
        tested+=1
        test=cat(q,target,inv(q),wi)
        rem,trace=dehn_reduce(test,rules)
        if not rem:
            return {"conjugator":[list(x) for x in q],"identity_word_before_reduction":[list(x) for x in test],
                    "dehn_trace":trace,"candidates_tested":tested}
    return {"conjugator":None,"candidates_tested":tested}
def main():
    peripheral=json.loads((ROOT/"certificados/borromean_stage439_wirtinger_peripheral_reduction.json").read_text())
    marking=json.loads((ROOT/"certificados/borromean_stage330_cyclic_peripheral_markings.json").read_text())
    presentation=json.loads((ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json").read_text())
    rels=[[(g,int(s)) for g,s in presentation["target_presentation"]["relators"][f"R{i}"]] for i in (1,2,3)]
    rules=rules_for(rels)
    results=[]
    for c in peripheral["components"]:
        j=c["wirtinger_component"]; key=str(j)
        mu=[(g,int(s)) for g,s in c["words"]["meridian_lift"]["wirtinger_word"]]
        lon=[(g,int(s)) for g,s in c["words"]["longitude_kernel"]["wirtinger_word"]]
        pref=[(g,int(s)) for g,s in marking["component_markings"][key]["peripheral_images"]["preferred_longitude"]]
        comm=cat(mu,lon,inv(mu),inv(lon))
        comm_rem,comm_trace=dehn_reduce(comm,rules)
        tests={
          "meridian_to_named":find_conjugator(mu,[(f"m{j}",1)],rules,MAXLEN),
          "longitude_to_preferred":find_conjugator(lon,pref,rules,MAXLEN),
          "longitude_to_inverse_preferred":find_conjugator(lon,inv(pref),rules,MAXLEN)
        }
        results.append({
          "boundary_component":c["boundary_component"],"wirtinger_component":j,
          "based_meridian_word":[list(x) for x in mu],"based_longitude_word":[list(x) for x in lon],
          "based_pair_commutator":[list(x) for x in comm],
          "based_pair_commutator_dehn_remainder":[list(x) for x in comm_rem],
          "based_pair_commutator_dehn_trace":comm_trace,
          "based_pair_commutator_certified_trivial_by_dehn_reduction":not comm_rem,
          "reconfirmed_previous_exact_meridian_match":(c["boundary_component"]==2 and tests["meridian_to_named"]["conjugator"]==[]),
          "conjugacy_tests":tests
        })
        print("Boundary",c["boundary_component"],"component",j,
              "commutator_remainder",len(comm_rem),
              "conjugators",{k:(None if v["conjugator"] is None else len(v["conjugator"])) for k,v in tests.items()})
    payload={
      "stage":444,"status":"bounded_search_inconclusive_no_new_peripheral_certificates" if not any(
        x["based_pair_commutator_certified_trivial_by_dehn_reduction"] or
        (any(v["conjugator"] is not None for v in x["conjugacy_tests"].values()) and
         not x["reconfirmed_previous_exact_meridian_match"]) for x in results
      ) else "new_positive_peripheral_certificate_found",
      "known_positive_reconfirmed":"Boundary component 2 meridian equals m1 with empty conjugator; this was already established in Stages 439–440 and is not a new Stage 444 result.",
      "sources":["certificados/borromean_stage439_wirtinger_peripheral_reduction.json",
                 "certificados/borromean_stage330_cyclic_peripheral_markings.json",
                 "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"],
      "relator_lengths":[len(x) for x in rels],"dehn_rule_count":sum(map(len,rules.values())),
      "dehn_replacement_minimum_length":6,"conjugator_search_maximum_reduced_length":MAXLEN,
      "reduced_conjugators_tested_per_failed_test":sum(1 for _ in words_upto(MAXLEN)),
      "results":results,
      "method":"Exact Dehn substitutions from the three length-10 relators are used only as sound equality certificates. For each peripheral word, search all freely reduced conjugators of length at most six. Separately reduce the commutator of the based meridian and longitude words. Successful reductions prove identities in the presented group; failures remain inconclusive because the presentation is not known to be Dehn.",
      "limitations":["No completeness theorem for the Dehn reducer is assumed.","A failed bounded conjugator search is not proof of nonconjugacy.","A commutator that does not Dehn-reduce to empty is not evidence that the torus loops fail to commute.","No ambient isotopy or explicit diagram-to-triangulation homeomorphism is established."],
      "verifier":"scripts/borromean_stage444_peripheral_conjugacy_extension.py"
    }
    out=ROOT/"certificados/borromean_stage444_peripheral_conjugacy_extension.json"
    out.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("Stage 444:",payload["status"])
    print("CERTIFICATE_JSON_BEGIN");print(json.dumps(payload,indent=2,sort_keys=True));print("CERTIFICATE_JSON_END")
if __name__=="__main__": main()
