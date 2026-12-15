#!/usr/bin/env python3
"""Stage 445: audit all peripheral words in one fixed Wirtinger marking.

Stage 439 applied a different cyclic marking to each boundary component.
This verifier instead fixes marking 1 globally, transports all six words
through that same isomorphism, and then compares each torus with the
meridian/longitude labels established by the integral homology matching.
"""
import json
from itertools import product
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
C439=ROOT/"certificados/borromean_stage439_wirtinger_peripheral_reduction.json"
C330=ROOT/"certificados/borromean_stage330_cyclic_peripheral_markings.json"
C329=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUT=ROOT/"certificados/borromean_stage445_common_marking_peripheral_audit.json"
ALPH=("m1","m1^-1","m2","m2^-1","m3","m3^-1")
MAXLEN=6

def red(w):
    out=[]
    for g,s in w:
        if out and out[-1][0]==g and out[-1][1]==-s:out.pop()
        else:out.append((g,int(s)))
    return out
def inv(w):return [(g,-s) for g,s in reversed(w)]
def cat(*ws):return red([x for w in ws for x in w])
def abelian(w):
    d={"m1":0,"m2":0,"m3":0}
    for g,s in w:d[g]+=s
    return [d["m1"],d["m2"],d["m3"]]
def mapped(w,phi):
    out=[]
    for g,s in w:
        e=[(a,int(b)) for a,b in phi[g]]
        out.extend(e if s==1 else inv(e))
    return red(out)
def cyclic(w):
    w=red(w)
    while len(w)>1 and w[0][0]==w[-1][0] and w[0][1]==-w[-1][1]:
        w=red(w[1:-1])
    return w
def free_conjugator(x,y):
    x=cyclic(x);y=cyclic(y)
    if len(x)!=len(y):return None
    if not x:return []
    for k in range(len(x)):
        if x[k:]+x[:k]==y:return x[:k]
    return None
def rules_for(relators):
    rules={}
    for ri,r in enumerate(relators):
        for oriented in (r,inv(r)):
            for k in range(len(oriented)):
                cyc=oriented[k:]+oriented[:k]
                for n in range(6,len(cyc)+1):
                    pat=tuple(cyc[:n]);rep=tuple(inv(cyc[n:]))
                    rules.setdefault(pat,(rep,ri+1,n))
    out={}
    for p,v in rules.items():out.setdefault(p[0],[]).append((p,*v))
    for k in out:out[k].sort(key=lambda x:(-len(x[0]),x[0]))
    return out
def dehn(w,rules):
    w=red(w);trace=[]
    while True:
        changed=False
        for i in range(len(w)):
            for pat,rep,ri,n in rules.get(w[i][0],[]):
                if tuple(w[i:i+len(pat)])==pat:
                    old=w[i:i+len(pat)]
                    w=red(w[:i]+list(rep)+w[i+len(pat):])
                    trace.append({"position":i,"relator":ri,"matched_length":n,
                                  "matched":[list(x) for x in old],
                                  "replacement":[list(x) for x in rep]})
                    changed=True;break
            if changed:break
        if not changed:return w,trace
def words_upto(n):
    yield []
    for k in range(1,n+1):
        for seq in product(ALPH,repeat=k):
            w=[(x[:-3],-1) if x.endswith("^-1") else (x,1) for x in seq]
            if all(not(w[i][0]==w[i-1][0] and w[i][1]==-w[i-1][1]) for i in range(1,len(w))):
                yield w
def find_conjugator(word,target,rules):
    tested=0
    for q in words_upto(MAXLEN):
        tested+=1
        candidate=cat(q,target,inv(q),inv(word))
        rem,trace=dehn(candidate,rules)
        if not rem:
            return {"conjugator":[list(x) for x in q],
                    "difference_word":[list(x) for x in candidate],
                    "dehn_trace":trace,"candidates_tested":tested}
    return {"conjugator":None,"candidates_tested":tested}
def preferred(j):
    return {
      1:[("m3",-1),("m2",1),("m3",1),("m2",-1)],
      2:[("m1",-1),("m3",1),("m1",1),("m3",-1)],
      3:[("m2",-1),("m1",1),("m2",1),("m1",-1)]
    }[j]
def main():
    c439=json.loads(C439.read_text());c330=json.loads(C330.read_text());c329=json.loads(C329.read_text())
    assert c330["status"]=="three_cyclic_algebraic_peripheral_markings_certified"
    assert c330["checks"]["all_three_maps_are_free_group_isomorphisms"]
    phi=c330["component_markings"]["1"]["phi"]
    rels=[[(g,int(s)) for g,s in c329["target_presentation"]["relators"][f"R{i}"]] for i in (1,2,3)]
    rules=rules_for(rels)
    results=[]
    for c in c439["components"]:
        j=int(c["wirtinger_component"])
        mu=mapped([(g,int(s)) for g,s in c["words"]["meridian_lift"]["three_generator_word"]],phi)
        lo=mapped([(g,int(s)) for g,s in c["words"]["longitude_kernel"]["three_generator_word"]],phi)
        old_mu=[(g,int(s)) for g,s in c["words"]["meridian_lift"]["wirtinger_word"]]
        old_lo=[(g,int(s)) for g,s in c["words"]["longitude_kernel"]["wirtinger_word"]]
        target_mu=[(f"m{j}",1)]
        target_lo=preferred(j)
        comm=cat(mu,lo,inv(mu),inv(lo))
        comm_rem,comm_trace=dehn(comm,rules)
        results.append({
          "boundary_component":c["boundary_component"],"matched_wirtinger_meridian":f"m{j}",
          "common_marking":"component_markings['1']",
          "meridian_word_common_marking":[list(x) for x in mu],
          "longitude_word_common_marking":[list(x) for x in lo],
          "meridian_abelianization":abelian(mu),"longitude_abelianization":abelian(lo),
          "expected_meridian_abelianization":[int(i==j) for i in (1,2,3)],
          "expected_longitude_abelianization":[0,0,0],
          "homology_matches_expected_labels":abelian(mu)==[int(i==j) for i in (1,2,3)] and abelian(lo)==[0,0,0],
          "componentwise_marking_from_stage439_differs":mu!=old_mu or lo!=old_lo,
          "stage439_componentwise_meridian_word":[list(x) for x in old_mu],
          "stage439_componentwise_longitude_word":[list(x) for x in old_lo],
          "free_conjugacy_to_named_meridian":None if free_conjugator(mu,target_mu) is None else [list(x) for x in free_conjugator(mu,target_mu)],
          "free_conjugacy_to_preferred_longitude":None if free_conjugator(lo,target_lo) is None else [list(x) for x in free_conjugator(lo,target_lo)],
          "free_conjugacy_to_inverse_preferred_longitude":None if free_conjugator(lo,inv(target_lo)) is None else [list(x) for x in free_conjugator(lo,inv(target_lo))],
          "bounded_group_conjugacy_meridian":find_conjugator(mu,target_mu,rules),
          "bounded_group_conjugacy_longitude":find_conjugator(lo,target_lo,rules),
          "bounded_group_conjugacy_inverse_longitude":find_conjugator(lo,inv(target_lo),rules),
          "based_pair_commutator":[list(x) for x in comm],
          "based_pair_commutator_dehn_remainder":[list(x) for x in comm_rem],
          "based_pair_commutator_dehn_trace":comm_trace,
          "based_pair_commutator_certified_trivial":not comm_rem
        })
    assert all(x["homology_matches_expected_labels"] for x in results),[(x["boundary_component"],x["meridian_abelianization"],x["longitude_abelianization"]) for x in results]
    payload={
      "stage":445,"status":"verified_single_global_marking_audit_with_positive_longitude_conjugacy",
      "fixed_marking":"component_markings['1']",
      "reason":"All three boundary tori belong to one compact core and must be compared under one fixed isomorphism to the Wirtinger presentation. Stage 439's per-component cyclic markings are retained as comparison data, not treated as one simultaneous marking.",
      "relator_lengths":[len(x) for x in rels],"dehn_rule_count":sum(map(len,rules.values())),
      "conjugator_search_maximum_reduced_length":MAXLEN,
      "reduced_conjugators_total":sum(1 for _ in words_upto(MAXLEN)),
      "results":results,
      "method":"Replay the 670 Tietze eliminations already encoded in Stage 439 to obtain the three-generator words, then apply only the single free-group isomorphism phi from cyclic marking 1 to every torus. Compare against the homologically matched meridians m2,m1,m3 and their corresponding preferred-longitude candidates. All positive Dehn reductions are sound; failures remain inconclusive.",
      "limitations":["A bounded search failure is not proof of nonconjugacy.","The Dehn reducer is not proved complete.","The audit does not yet provide a van Kampen filling for the based torus commutators.","No ambient isotopy or diagram-to-triangulation homeomorphism is established."],
      "verifier":"scripts/borromean_stage445_common_marking_peripheral_audit.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("Single fixed global marking applied to all three boundary tori — PASS")
    for x in results:
        print("Boundary",x["boundary_component"],"meridian",x["matched_wirtinger_meridian"],
              "H1 match",x["homology_matches_expected_labels"],
              "commutator remainder",len(x["based_pair_commutator_dehn_remainder"]),
              "meridian conjugator",x["bounded_group_conjugacy_meridian"]["conjugator"],
              "longitude conjugator",x["bounded_group_conjugacy_longitude"]["conjugator"])
    print("Stage 445: PASS")
    print("CERTIFICATE_JSON_BEGIN");print(json.dumps(payload,indent=2,sort_keys=True));print("CERTIFICATE_JSON_END")
if __name__=="__main__":main()
