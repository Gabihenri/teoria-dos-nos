#!/usr/bin/env python3
"""Stage 583-B: strict relator-conjugacy filter on Stage 583-A automorphisms.

This sufficient test requires a free-group automorphism to permute the three
Wirtinger relator conjugacy classes, allowing inversion. Failure is not proof
that the map fails to preserve the full normal closure.
"""
import hashlib, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
S582=ROOT/"stage582_artifact/borromean_stage582_s4_conjugated_candidate_filter.json"
S583A=ROOT/"stage583a_artifact/borromean_stage583a_stallings_basis_audit.json"
OUT=ROOT/"certificados/borromean_stage583b_strict_relator_conjugacy_filter.json"
EXPECTED=(1184,1258,1184)

def red(w):
    out=[]
    for x in w:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

def inv(w): return tuple(-x for x in reversed(w))

def sub(w,images):
    out=[]
    for x in w: out.extend(images[abs(x)] if x>0 else inv(images[abs(x)]))
    return red(out)

def conjugacy_class(w):
    return {b[k:]+b[:k] for base in (tuple(w),inv(tuple(w))) for b in (base,) for k in range(len(b))}

def images_for(signs,cs):
    return {i:red(tuple(c)+(signs[i-1]*(i%3+1),)+inv(tuple(c))) for i,c in enumerate(cs,1)}

def matches(images,rels,classes):
    mapped=[sub(r,images) for r in rels]
    rows=[[j+1 for j,c in enumerate(classes) if w in c] for w in mapped]
    return mapped,rows,all(len(x)==1 for x in rows) and len({x[0] for x in rows})==3

def parse_relator(items):
    labels={"m1":1,"m2":2,"m3":3}
    return red([labels[g]*int(e) for g,e in items])

def main():
    base=json.loads(BASE.read_text())
    raw=S582.read_bytes(); s582=json.loads(raw); s583a=json.loads(S583A.read_text())
    assert base["stage"]==329 and s582["stage"]==582 and s583a["stage"]=="583-A"
    assert hashlib.sha256(raw).hexdigest()==s583a["input_sha256"]
    rels=[parse_relator(base["target_presentation"]["relators"][f"R{i}"]) for i in (1,2,3)]
    classes=[conjugacy_class(r) for r in rels]
    identity={1:(1,),2:(2,),3:(3,)}
    cyc={1:(2,),2:(3,),3:(1,)}
    cyc_inv={1:(3,),2:(1,),3:(2,)}
    bad={1:(1,1),2:(2,),3:(3,)}
    assert matches(identity,rels,classes)[2]
    assert matches(cyc,rels,classes)[2]
    assert matches(cyc_inv,rels,classes)[2]
    assert not matches(bad,rels,classes)[2]
    per=[]; total=0; accepted_total=0
    for k,part in enumerate(s582["per_sign_pattern"]):
        signs=tuple(part["signs"]); a=s583a["per_sign_pattern"][k]
        assert len(part["survivor_generator_conjugators"])==a["candidates_tested"]
        indices=a["automorphism_candidate_indices"]
        assert len(indices)==EXPECTED[k]
        accepted=[]; histogram={}; first=None
        for idx in indices:
            cs=part["survivor_generator_conjugators"][idx]
            images=images_for(signs,cs); mapped,rows,ok=matches(images,rels,classes)
            key=json.dumps(rows,separators=(",",":")); histogram[key]=histogram.get(key,0)+1
            record={"candidate_index":idx,"generator_conjugators":cs,
                    "generator_images":{str(i):list(images[i]) for i in (1,2,3)},
                    "relator_images":[list(w) for w in mapped],"relator_matches":rows}
            if ok: accepted.append(record)
            elif first is None: first=record
        total+=len(indices); accepted_total+=len(accepted)
        per.append({"signs":list(signs),"free_group_automorphisms_tested":len(indices),
                    "strict_relator_conjugacy_lifts":len(accepted),
                    "match_pattern_histogram":histogram,"first_failure_example":first,
                    "accepted_candidates":accepted})
    assert total==3626 and accepted_total==0
    assert [x["free_group_automorphisms_tested"] for x in per]==list(EXPECTED)
    payload={"stage":"583-B","status":"complete_strict_relator_conjugacy_filter_no_candidate",
      "method":"Substitute each Stage 583-A free-group automorphism into R1,R2,R3 and test exact cyclic conjugacy to a defining relator or its inverse; require a bijection of the three classes.",
      "criterion":"A free-group automorphism bijectively permuting the defining relator conjugacy classes preserves their normal closure and descends to an automorphism of the presented group.",
      "summary":{"stage582_candidates":19160,"free_group_automorphisms_tested":total,
        "strict_relator_conjugacy_lifts_found":accepted_total,
        "arbitrary_normal_closure_membership_proved":False,
        "all_presented_group_automorphisms_classified":False,
        "peripheral_transport_or_homeomorphism_proved":False},
      "per_sign_pattern":per,
      "limitations":["This is sufficient but not necessary: relator images may lie in the normal closure as products of conjugates without being conjugate to single defining relators.",
        "Only the radius-two conjugated cyclic family from Stage 582 is covered.",
        "No arbitrary automorphism classification, peripheral transport, or geometric homeomorphism is established."],
      "next":"Test exact normal-closure membership by van Kampen certificates or a stronger algebraic method; failure of this strict filter is not proof of non-descent."}
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload["summary"],indent=2))

if __name__=="__main__": main()
