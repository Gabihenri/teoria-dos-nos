#!/usr/bin/env python3
"""AH.7.22: locate signed KL cancellation within exact classes and individual components."""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, math
from pathlib import Path

EXPECTED_AH720="22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8"
WORDS=["00000000","00000001","00000011","00000101","00000111","00001001","00001011","00001111","00010001","00010011","00010101","00010111","00011011","00011111","00100101","00100111","00101011","00101101","00101111","00110011","00110111","00111111","01010101","01010111","01011011","01011111","01101111","01110111","01111111","11111111"]
HOLONOMIES=("{1,4}","{2,3}")
TOL=1e-12
HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah718",HERE/"analyze_stage583cz3ah7_18_exact_class_kl_contributions.py")
ah718=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah718)

def close(a,b,label):
    if abs(float(a)-float(b))>TOL: raise ValueError(f"{label}: {a} != {b}")
def load(path,expected,label):
    raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
    if digest!=expected: raise ValueError(f"{label} SHA-256 mismatch: {digest}")
    return json.loads(raw)
def signed(values):
    p=sum(x for x in values if x>0);n=sum(x for x in values if x<0)
    return {"positive_bits":p,"negative_bits":n,"net_bits":p+n,
            "cancellation_fraction":(-n/p if p>0 else None)}
def component_matrices(ah71,classes):
    by_root={}
    for item in ah71["joint_by_component_decompositions"]:
        root=int(item["component_root"])
        if root in by_root: raise ValueError("duplicate component root in AH.7.1")
        by_root[root]=ah718.matrix_from_component(item)
    class_by_root={}
    for c in classes:
        for root in c["roots"]:
            if root in class_by_root: raise ValueError("component belongs to multiple exact classes")
            class_by_root[root]=c
    if set(by_root)!=set(class_by_root): raise ValueError("AH.7.1 roots and exact-class partition differ")
    return [(root,class_by_root[root]["profile_id"],class_by_root[root]["exact_class_label"],
             class_by_root[root]["class_type"],by_root[root]) for root in sorted(by_root)]
def audit_group(items,reference):
    # Items are (root, profile_id, class label, type, 30x2 component matrix).
    results={}; negative_roots_by_h={}; all_weighted={x[0]:{"root":x[0],"profile_id":x[1],"exact_class_label":x[2],"class_type":x[3],
                                  "P":0.0,"N":0.0,"per_holonomy":{}} for x in items}
    total_all=sum(sum(map(sum,x[4])) for x in items)
    if total_all<=0: raise ValueError("empty group")
    for hi,h in enumerate(HOLONOMIES):
        N=sum(sum(row[hi] for row in x[4]) for x in items)
        if N==0:
            results[h]={"raw_decompositions":0,"weight":0.0,"MI_bits":0.0,"P":0.0,"N":0.0,"L":0.0,
                        "components":[],"classes":[]}
            continue
        row=[sum(x[4][w][hi] for x in items) for w in range(30)]
        col=[sum(x[4][w][hi] for w in range(30)) for x in items]
        cell_terms={}; class_acc={}
        for ix,x in enumerate(items):
            root,profile,label,ctype,m=x
            vals=[]
            for w in range(30):
                n=m[w][hi]
                if n and row[w] and col[ix]:
                    v=(n/N)*math.log2((n*N)/(row[w]*col[ix]))
                else:v=0.0
                vals.append(v)
            cell_terms[root]=vals
            rec=class_acc.setdefault(profile,{"profile_id":profile,"exact_class_label":label,"class_type":ctype,
                    "multiplicity":0,"P":0.0,"N":0.0,"L":0.0,"components_with_negative":0,
                    "components_with_positive":0,"components_with_both_signs":0,"component_rows":[]})
            rec["multiplicity"]+=1
            sp=signed(vals);rec["P"]+=sp["positive_bits"];rec["N"]+=sp["negative_bits"];rec["L"]+=sp["net_bits"]
            if sp["negative_bits"]<0:rec["components_with_negative"]+=1
            if sp["positive_bits"]>0:rec["components_with_positive"]+=1
            if sp["negative_bits"]<0 and sp["positive_bits"]>0:rec["components_with_both_signs"]+=1
            rec["component_rows"].append({"root":root,**sp})
        # Component terms must aggregate exactly to the AH.7.20 class x word matrix.
        ref_h=reference["groups"][GROUP_NAME]["holonomy_strata"][h]
        ref_by={c["profile_id"]:c for c in ref_h["class_contributions"]}
        for profile,rec in class_acc.items():
            terms_by_word=[sum(cell_terms[x[0]][w] for x in items if x[1]==profile) for w in range(30)]
            expected=ref_by[profile]["contribution_by_D8_bits"]
            for w,(a,b) in enumerate(zip(terms_by_word,expected)):
                close(a,b,f"component-to-class {GROUP_NAME}/{h}/{profile}/{WORDS[w]}")
            close(sum(terms_by_word),ref_by[profile]["class_total_KL_bits"],"component class total")
            rec["cancellation_fraction"]=-rec["N"]/rec["P"] if rec["P"]>0 else None
            rec["components_with_negative"] = sum(1 for z in rec["component_rows"] if z["negative_bits"]<0)
            rec["components_with_positive"] = sum(1 for z in rec["component_rows"] if z["positive_bits"]>0)
            rec["components_with_both_signs"] = sum(1 for z in rec["component_rows"] if z["negative_bits"]<0 and z["positive_bits"]>0)
            rec["top_negative_components"]=sorted([z for z in rec["component_rows"] if z["negative_bits"]<0],key=lambda z:(z["negative_bits"],z["root"]))[:10]
            rec["top_positive_components"]=sorted([z for z in rec["component_rows"] if z["positive_bits"]>0],key=lambda z:(-z["positive_bits"],z["root"]))[:10]
            del rec["component_rows"]
        P=sum(x["P"] for x in class_acc.values());neg=sum(x["N"] for x in class_acc.values());L=P+neg
        mi=float(ref_h["I_W_C_given_h_bits"]);close(L,mi,f"component MI {GROUP_NAME}/{h}")
        p_h=N/total_all
        comp_records=[]
        for root,profile,label,ctype,m in items:
            sp=signed(cell_terms[root])
            all_weighted[root]["P"]+=p_h*sp["positive_bits"]
            all_weighted[root]["N"]+=p_h*sp["negative_bits"]
            all_weighted[root]["per_holonomy"][h]=sp
            comp_records.append({"root":root,"profile_id":profile,**sp})
        negative_roots_by_h[h]=sorted(z["root"] for z in comp_records if z["negative_bits"]<0)
        results[h]={"raw_decompositions":N,"weight":p_h,"MI_bits":mi,"P":P,"N":neg,"L":L,
                    "cancellation_fraction":(-neg/P if P>0 else None),
                    "components_with_negative":sum(z["negative_bits"]<0 for z in comp_records),
                    "components_with_positive":sum(z["positive_bits"]>0 for z in comp_records),
                    "components_with_both_signs":sum(z["negative_bits"]<0 and z["positive_bits"]>0 for z in comp_records),
                    "classes":sorted([{k:v for k,v in z.items() if k not in ("top_negative_components","top_positive_components")} |
                       {"top_negative_components":z["top_negative_components"],"top_positive_components":z["top_positive_components"]}
                       for z in class_acc.values()],key=lambda z:(z["profile_id"])),
                    "components_top_negative":sorted([z for z in comp_records if z["negative_bits"]<0],key=lambda z:(z["negative_bits"],z["root"]))[:25],
                    "components_top_positive":sorted([z for z in comp_records if z["positive_bits"]>0],key=lambda z:(-z["positive_bits"],z["root"]))[:25]}
    for root,z in all_weighted.items():
        z.update(signed([z["P"],z["N"]]))
        z["cancellation_fraction"]=-z["N"]/z["P"] if z["P"]>0 else None
    wclasses={}
    for z in all_weighted.values():
        q=wclasses.setdefault(z["profile_id"],{"profile_id":z["profile_id"],"exact_class_label":z["exact_class_label"],
             "class_type":z["class_type"],"multiplicity":0,"P":0.0,"N":0.0,"L":0.0,
             "components_with_negative":0,"components_with_positive":0,"components_with_both_signs":0,
             "component_rows":[]})
        q["multiplicity"]+=1;q["P"]+=z["P"];q["N"]+=z["N"];q["L"]+=z["net_bits"]
        if z["negative_bits"]<0:q["components_with_negative"]+=1
        if z["positive_bits"]>0:q["components_with_positive"]+=1
        if z["negative_bits"]<0 and z["positive_bits"]>0:q["components_with_both_signs"]+=1
        q["component_rows"].append({"root":z["root"],"positive_bits":z["P"],"negative_bits":z["N"],"net_bits":z["net_bits"]})
    for q in wclasses.values():
        q["cancellation_fraction"]=-q["N"]/q["P"] if q["P"]>0 else None
        q["top_negative_components"]=sorted([z for z in q["component_rows"] if z["negative_bits"]<0],key=lambda z:(z["negative_bits"],z["root"]))[:10]
        q["top_positive_components"]=sorted([z for z in q["component_rows"] if z["positive_bits"]>0],key=lambda z:(-z["positive_bits"],z["root"]))[:10]
        del q["component_rows"]
    ptotal=sum(z["P"] for z in all_weighted.values());ntotal=sum(z["N"] for z in all_weighted.values())
    weighted_mi=sum(results[h]["weight"]*results[h]["MI_bits"] for h in HOLONOMIES)
    close(ptotal+ntotal,weighted_mi,f"weighted global MI {GROUP_NAME}")
    refg=reference["groups"][GROUP_NAME]
    close(weighted_mi,refg["I_W_C_given_H_bits"],"AH.7.20 weighted MI")
    return {"component_count":len(items),"raw_decompositions_total":total_all,"I_W_C_given_H_bits":weighted_mi,
        "P":ptotal,"N":ntotal,"L":ptotal+ntotal,"cancellation_fraction":-ntotal/ptotal if ptotal>0 else None,
        "components_with_negative":sum(z["negative_bits"]<0 for z in all_weighted.values()),
        "components_with_positive":sum(z["positive_bits"]>0 for z in all_weighted.values()),
        "components_with_both_signs":sum(z["negative_bits"]<0 and z["positive_bits"]>0 for z in all_weighted.values()),
        "negative_component_overlap_between_holonomies":{"H_1_4_count":len(negative_roots_by_h["{1,4}"]),
            "H_2_3_count":len(negative_roots_by_h["{2,3}"]),
            "intersection_count":len(set(negative_roots_by_h["{1,4}"]) & set(negative_roots_by_h["{2,3}"])),
            "union_count":len(set(negative_roots_by_h["{1,4}"]) | set(negative_roots_by_h["{2,3}"])),
            "only_H_1_4_count":len(set(negative_roots_by_h["{1,4}"]) - set(negative_roots_by_h["{2,3}"])),
            "only_H_2_3_count":len(set(negative_roots_by_h["{2,3}"]) - set(negative_roots_by_h["{1,4}"]))},
        "negative_mass_concentration":{"top_4_component_share":sum(-z["negative_bits"] for z in sorted([q for q in all_weighted.values() if q["negative_bits"]<0],key=lambda q:(q["negative_bits"],q["root"]))[:4])/(-ntotal) if ntotal<0 else None},
        "holonomy_strata":results,
        "classes":sorted(wclasses.values(),key=lambda z:(z["N"],z["profile_id"])),
        "components_top_negative":sorted([z for z in all_weighted.values() if z["negative_bits"]<0],key=lambda z:(z["negative_bits"],z["root"]))[:50],
        "components_top_positive":sorted([z for z in all_weighted.values() if z["positive_bits"]>0],key=lambda z:(-z["positive_bits"],z["root"]))[:50]}
GROUP_NAME="global"
def analyze(ah71,ab,ah716,ah717,ah720):
    if ah720.get("status")!="validated":raise ValueError("AH.7.20 artifact invalid")
    classes=ah718.prepare_classes(ah71,ab,ah716,ah717)
    items=component_matrices(ah71,classes)
    all_classes=[c for c in classes if sum(map(sum,c["matrix"]))>0]
    positive=[c for c in all_classes if c["local_MI_bits"]>1e-15]
    zero=[c for c in all_classes if c["local_MI_bits"]<=1e-15]
    groups={"global":all_classes,"positive_local_MI_group":positive,"zero_local_MI_complement":zero}
    output={}
    global GROUP_NAME
    for name,selected in groups.items():
        roots={r for c in selected for r in c["roots"]}
        GROUP_NAME=name
        output[name]=audit_group([x for x in items if x[0] in roots],ah720)
    return {"status":"validated","stage":"AH.7.22","source":{
       "AH.7.1":"49803451685 / 17008002286","583-AB":"49766437176 / 16981704053",
       "AH.7.16":"49910985832 / 17051836325","AH.7.17":"49911648969 / 17050673060",
       "AH.7.20":"49914222969 / 17052946470 / "+EXPECTED_AH720},
       "formula":"Per-component signed KL cell contribution k(w,c,h); no equal allocation of class totals.",
       "tolerance_bits":TOL,"class_counts":{"path_bearing":len(classes),"global":len(all_classes),
       "positive_local_MI":len(positive),"zero_local_MI":len(zero)},
       "groups":output,"interpretation_limit":"Finite weighted census and exact labelled-graph isomorphism classes only; no IID inference, significance, causality, or topological invariance."}
def main():
    p=argparse.ArgumentParser()
    for n in ("ah71","ab","ah716","ah717"):p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--ah720",type=Path,required=True);p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    data={"ah71":ah718.load_json(a.ah71,"ah71"),"ab":ah718.load_json(a.ab,"ab"),
          "ah716":ah718.load_json(a.ah716,"ah716"),"ah717":ah718.load_json(a.ah717,"ah717"),
          "ah720":load(a.ah720,EXPECTED_AH720,"AH.7.20")}
    result=analyze(data["ah71"],data["ab"],data["ah716"],data["ah717"],data["ah720"])
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":result["status"],"groups":{k:{"P":v["P"],"N":v["N"],"L":v["L"],
      "components_with_negative":v["components_with_negative"]} for k,v in result["groups"].items()}},sort_keys=True))
if __name__=="__main__":main()
