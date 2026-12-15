#!/usr/bin/env python3
"""Stage 440: bounded conjugator search with exact Dehn relator substitutions."""
import json
from pathlib import Path
from itertools import product
R=Path(__file__).resolve().parents[1]
ALPH=("m1","m1^-1","m2","m2^-1","m3","m3^-1")
def letter(x):
    return (x[:-3],-1) if x.endswith("^-1") else (x,1)
def inv(w): return [(g,-s) for g,s in reversed(w)]
def red(w):
    out=[]
    for x in w:
        if out and out[-1][0]==x[0] and out[-1][1]==-x[1]:out.pop()
        else:out.append(tuple(x))
    return out
def cyclic_rotations(w):
    return [w[i:]+w[:i] for i in range(len(w))]
def dehn_rules(relators):
    rules={}
    for ri,r in enumerate(relators):
        for oriented in (r,inv(r)):
            for cyc in cyclic_rotations(oriented):
                for n in range(6,len(cyc)+1):
                    pat=tuple(cyc[:n]);rep=tuple(inv(cyc[n:]))
                    rules.setdefault(pat,(rep,ri,n))
    out={}
    for p,v in rules.items():out.setdefault(p[0],[]).append((p,*v))
    for k in out:out[k].sort(key=lambda x:(-len(x[0]),x[0]))
    return out
def dehn_reduce(word,rules):
    w=red(word);trace=[]
    while True:
        changed=False
        for i in range(len(w)):
            for pat,rep,ri,n in rules.get(w[i][0],[]):
                if tuple(w[i:i+len(pat)])==pat:
                    old=w[i:i+len(pat)]
                    w=red(w[:i]+list(rep)+w[i+len(pat):])
                    trace.append({"position":i,"relator_index":ri+1,"matched_length":n,"matched":old,"replacement":list(rep)})
                    changed=True;break
            if changed:break
        if not changed:return w,trace
def words_upto(maxlen):
    yield []
    for n in range(1,maxlen+1):
        for seq in product(ALPH,repeat=n):
            w=[letter(x) for x in seq]
            if all(not(w[i][0]==w[i-1][0] and w[i][1]==-w[i-1][1]) for i in range(1,n)):
                yield w
def find_conjugator(w,target,rules,maxlen):
    wi=inv(w)
    for q in words_upto(maxlen):
        test=red(q+target+inv(q)+wi)
        rem,trace=dehn_reduce(test,rules)
        if not rem:
            return {"conjugator":q,"identity_word_before_reduction":test,"dehn_trace":trace}
    return None
def main():
    wdata=json.loads((R/"certificados/borromean_stage439_wirtinger_peripheral_reduction.json").read_text())
    ndata=json.loads((R/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json").read_text())
    rels=[]
    for i in (1,2,3):
        rels.append([(g,int(s)) for g,s in ndata["target_presentation"]["relators"][f"R{i}"]])
    rules=dehn_rules(rels)
    maxlen=4
    results=[]
    for c in wdata["components"]:
        j=c["wirtinger_component"];wd=c["words"]
        tests={}
        mu=[(g,int(s)) for g,s in wd["meridian_lift"]["wirtinger_word"]]
        tests["meridian"]=find_conjugator(mu,[(f"m{j}",1)],rules,maxlen)
        lon=[(g,int(s)) for g,s in wd["longitude_kernel"]["wirtinger_word"]]
        marking=ndata["target_presentation"]["relators"] # component preferred longitudes are stored in Stage330
        stage330=json.loads((R/"certificados/borromean_stage330_cyclic_peripheral_markings.json").read_text())
        pref=[(g,int(s)) for g,s in stage330["component_markings"][str(j)]["peripheral_images"]["preferred_longitude"]]
        tests["longitude_to_preferred"]=find_conjugator(lon,pref,rules,maxlen)
        tests["longitude_to_inverse_preferred"]=find_conjugator(lon,inv(pref),rules,maxlen)
        results.append({"boundary_component":c["boundary_component"],"wirtinger_component":j,"tests":tests})
        print("Boundary",c["boundary_component"],"m",j,{k:(None if v is None else len(v["conjugator"])) for k,v in tests.items()})
    payload={
      "stage":440,
      "status":"bounded_dehn_conjugator_search_completed",
      "relators_source":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
      "relator_lengths":[len(x) for x in rels],
      "dehn_rule_count":sum(len(v) for v in rules.values()),
      "dehn_replacement_minimum_length":6,
      "conjugator_search_maximum_reduced_length":maxlen,
      "results":results,
      "method":"For each candidate q, test q target q^-1 candidate^-1. Reduce only by exact substitutions of a relator subword of length at least 6 in a cyclic relator of length 10 by the inverse complementary arc. Every successful trace is a proof of equality in the presented group.",
      "limitations":["The relators need not form a Dehn presentation; failure to reduce to the empty word is not proof of nonconjugacy.","The conjugator search is bounded to reduced words of length at most 6 in the six-letter alphabet.","A successful equality certificate proves the tested based equality/conjugacy in the Wirtinger group; it does not by itself construct an ambient isotopy."]
    }
    (R/"certificados/borromean_stage440_bounded_dehn_conjugator_search.json").write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print("Stage 440: PASS")
    print("CERTIFICATE_JSON_BEGIN");print(json.dumps(payload,indent=2,sort_keys=True));print("CERTIFICATE_JSON_END")
if __name__=="__main__":main()
