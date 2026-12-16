#!/usr/bin/env python3
"""AH.7.24: component x D8 signed KL transitions across holonomies."""
from __future__ import annotations
import argparse, collections, hashlib, importlib.util, json, math
from pathlib import Path

EXPECTED={
 "ah71":"42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87",
 "ab":"52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1",
 "ah716":"b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206",
 "ah717":"68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c",
 "ah720":"22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8",
 "ah723":"e3f1cbcad970a11bf67e20b9a34eff8aa2bd402f5833ba97235fc01f15f542e8",
}
HOLONOMIES=("{1,4}","{2,3}")
EPS=1e-15
TOL=1e-12
HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah718",HERE/"analyze_stage583cz3ah7_18_exact_class_kl_contributions.py")
ah718=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah718)

def load_json(path,key):
    raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
    if digest!=EXPECTED[key]:raise ValueError(f"{key} SHA-256 mismatch: {digest}")
    return json.loads(raw),digest

def close(a,b,label,tol=TOL):
    if abs(float(a)-float(b))>tol:raise ValueError(f"{label}: {a} != {b}")

def sign(x,eps=EPS):
    x=float(x)
    if not math.isfinite(x):raise ValueError("non-finite signed term")
    return "0" if abs(x)<=eps else ("+" if x>0 else "-")

def transition(x,y,eps=EPS):
    return f"{sign(x,eps)}>{sign(y,eps)}"

def compute_component_terms(classes):
    components=[(int(root),c["profile_id"],c["exact_class_label"],c["class_type"],c["matrix"])
                for c in classes if sum(map(sum,c["matrix"]))>0 for root in c["roots"]]
    if len(components)!=20909:raise ValueError(f"expected 20,909 positive-C8 components, got {len(components)}")
    result={};raw_totals={}
    for hi,h in enumerate(HOLONOMIES):
        total=sum(sum(m[w][hi] for w in range(30)) for _,_,_,_,m in components)
        row_totals=[sum(m[w][hi] for _,_,_,_,m in components) for w in range(30)]
        col_totals={root:sum(m[w][hi] for w in range(30)) for root,_,_,_,m in components}
        per_component={}
        for root,pid,label,ctype,m in components:
            vals=[]
            for w in range(30):
                n=m[w][hi]
                v=(n/total)*math.log2((n*total)/(row_totals[w]*col_totals[root])) if n and row_totals[w] and col_totals[root] else 0.0
                vals.append(v)
            per_component[root]=vals
        result[h]=per_component;raw_totals[h]=total
    return components,result,raw_totals

def audit_transitions(components,terms,words,ah720,ah723):
    if len(words)!=30:raise ValueError("D8 word order must have 30 entries")
    roots_by_profile=collections.defaultdict(list)
    component_meta={}
    for root,pid,label,ctype,m in components:
        roots_by_profile[pid].append(root);component_meta[root]=(pid,label,ctype)
    total_counts=collections.Counter()
    class_counts=collections.defaultdict(collections.Counter)
    word_counts=collections.defaultdict(collections.Counter)
    reversal_rows=[]
    min_nonzero=math.inf
    for root,pid,label,ctype,m in components:
        for w,word in enumerate(words):
            a=terms[HOLONOMIES[0]][root][w];b=terms[HOLONOMIES[1]][root][w]
            key=transition(a,b)
            total_counts[key]+=1;class_counts[pid][key]+=1;word_counts[word][key]+=1
            for x in (a,b):
                if sign(x)!="0":min_nonzero=min(min_nonzero,abs(x))
            if key in ("+>-","->+"):
                reversal_rows.append({"component_root":root,"profile_id":pid,"exact_class_label":label,
                    "class_type":ctype,"word":word,"transition":key,
                    "H_1_4_bits":a,"H_2_3_bits":b,"absolute_change_bits":abs(b-a)})
    if sum(total_counts.values())!=len(components)*30:raise ValueError("component-word transition count mismatch")
    # Component terms must reproduce every exact-class x D8 term in AH.7.20.
    max_recon=0.0;class_recon={}
    for h in HOLONOMIES:
        refs={r["profile_id"]:r for r in ah720["groups"]["global"]["holonomy_strata"][h]["class_contributions"]}
        for pid,roots in roots_by_profile.items():
            for w in range(30):
                summed=sum(terms[h][root][w] for root in roots)
                expected=float(refs[pid]["contribution_by_D8_bits"][w])
                err=abs(summed-expected);max_recon=max(max_recon,err)
                close(summed,expected,f"component-class D8 {h}/{pid}/{words[w]}")
        class_recon[h]={"class_count":len(roots_by_profile),"max_abs_error_bits":
            max(abs(sum(terms[h][root][w] for root in roots)-
                float(refs[pid]["contribution_by_D8_bits"][w]))
                for pid,roots in roots_by_profile.items() for w in range(30))}
    # The AH.7.23 class-level transition table, multiplied by class multiplicity,
    # must equal the individual-component transition census.
    ref23=ah723["groups"]["global"]["classes"]
    ref_by={r["profile_id"]:r for r in ref23}
    for pid,roots in roots_by_profile.items():
        if pid not in ref_by:raise ValueError(f"AH.7.23 missing class {pid}")
        expected=collections.Counter({k:int(v)*len(roots) for k,v in ref_by[pid]["transition_counts"].items()})
        if class_counts[pid]!=expected:
            raise ValueError(f"component transitions do not reproduce AH.7.23 x multiplicity for {pid}")
    expected_total=collections.Counter()
    for pid,roots in roots_by_profile.items():
        for k,v in ref_by[pid]["transition_counts"].items():expected_total[k]+=int(v)*len(roots)
    if total_counts!=expected_total:raise ValueError("component transition census differs from AH.7.23 weighted by multiplicity")

    # Verify term vectors are identical among members of each repeated exact class.
    max_spread=0.0;class_rows=[]
    for pid,roots in sorted(roots_by_profile.items()):
        spread=0.0
        for h in HOLONOMIES:
            for w in range(30):
                vals=[terms[h][root][w] for root in roots]
                spread=max(spread,max(vals)-min(vals))
        max_spread=max(max_spread,spread)
        cc=class_counts[pid]
        class_rows.append({"profile_id":pid,"exact_class_label":component_meta[roots[0]][1],
            "class_type":component_meta[roots[0]][2],"multiplicity":len(roots),
            "transition_counts":dict(sorted(cc.items())),
            "component_word_reversal_cells":cc["+>-"]+cc["->+"],
            "components_with_at_least_one_reversal":sum(
                any(x["component_root"]==root for x in reversal_rows) for root in roots),
            "max_within_class_per_component_term_spread_bits":spread})
    if max_spread>TOL:raise ValueError("per-component terms vary within exact class beyond tolerance")

    reversals=sorted(reversal_rows,key=lambda x:(x["profile_id"],x["word"]))
    if len(reversals)!=4 or len({x["component_root"] for x in reversals})!=3:
        raise ValueError("unexpected component-level reversal count")
    if {x["profile_id"] for x in reversals}!={"P04","P13","P20"}:
        raise ValueError("unexpected classes with component-level reversals")
    by_h={}
    for h in HOLONOMIES:
        by_h[h]={"components_with_negative":sum(any(sign(v)=="-" for v in terms[h][root]) for root,_,_,_,_ in components),
            "components_with_positive":sum(any(sign(v)=="+" for v in terms[h][root]) for root,_,_,_,_ in components)}
    return {"component_count":len(components),"component_word_cells":len(components)*30,
        "transition_counts":dict(sorted(total_counts.items())),
        "reversal_count":len(reversals),"components_with_reversal":len({x["component_root"] for x in reversals}),
        "reversal_class_counts":dict(collections.Counter(x["profile_id"] for x in reversals)),
        "reversals":reversals,"per_holonomy_component_incidence":by_h,
        "minimum_nonzero_absolute_component_term_bits":min_nonzero,
        "sign_epsilon_bits":EPS,"component_to_class_D8_reconciliation":class_recon,
        "maximum_within_class_component_term_spread_bits":max_spread,
        "classes":class_rows,"D8_word_transition_counts":{k:dict(sorted(v.items())) for k,v in sorted(word_counts.items())}}

def analyze(ah71,ab,ah716,ah717,ah720,ah723):
    if ah720.get("status")!="validated" or ah723.get("status")!="validated":
        raise ValueError("AH.7.20/AH.7.23 source status invalid")
    if ah723.get("source",{}).get("AH.7.20_JSON_SHA256")!=EXPECTED["ah720"]:
        raise ValueError("AH.7.23 does not reference the expected AH.7.20 source")
    classes=ah718.prepare_classes(ah71,ab,ah716,ah717)
    components,terms,raw=compute_component_terms(classes)
    words=ah720["D8_class_order"]
    out=audit_transitions(components,terms,words,ah720,ah723)
    return {"status":"validated","stage":"AH.7.24",
        "sources":{"AH.7.1":"run 49803451685 / artifact 17008002286 / JSON SHA-256 "+EXPECTED["ah71"],
          "583-AB":"run 49766437176 / artifact 16981704053 / JSON SHA-256 "+EXPECTED["ab"],
          "AH.7.16":"run 49910985832 / artifact 17051836325 / JSON SHA-256 "+EXPECTED["ah716"],
          "AH.7.17":"run 49911648969 / artifact 17050673060 / JSON SHA-256 "+EXPECTED["ah717"],
          "AH.7.20":"run 49914222969 / artifact 17052946470 / JSON SHA-256 "+EXPECTED["ah720"],
          "AH.7.23":"run 49917108484 / artifact 17054895793 / JSON SHA-256 "+EXPECTED["ah723"]},
        "formula":"k(w,c,h)=(n_wch/N_h) log2(n_wch*N_h/(n_wh*n_ch)); terms computed separately for each component and holonomy, then sign-classified.",
        "class_partition":{"path_bearing_classes":len(classes),"positive_C8_classes":len({c["profile_id"] for c in classes if sum(map(sum,c["matrix"]))>0}),
          "positive_C8_components":len(components)},
        "raw_decompositions_by_holonomy":raw,"global":out,
        "interpretation_limit":"Finite empirical census decomposed by exact labelled-graph isomorphism class. Component-level signs are descriptive properties of this fixed weighted decomposition; no IID inference, significance, causality, topological invariance, or universal behavior."}

def main():
    p=argparse.ArgumentParser()
    for n in ("ah71","ab","ah716","ah717","ah720","ah723"):p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    data={};digests={}
    for n in ("ah71","ab","ah716","ah717","ah720","ah723"):data[n],digests[n]=load_json(getattr(a,n),n)
    result=analyze(*(data[n] for n in ("ah71","ab","ah716","ah717","ah720","ah723")))
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":result["status"],"component_count":result["global"]["component_count"],
      "transitions":result["global"]["transition_counts"],"reversals":result["global"]["reversals"],
      "max_reconciliation_error":max(x["max_abs_error_bits"] for x in result["global"]["component_to_class_D8_reconciliation"].values())},sort_keys=True))
if __name__=="__main__":main()
