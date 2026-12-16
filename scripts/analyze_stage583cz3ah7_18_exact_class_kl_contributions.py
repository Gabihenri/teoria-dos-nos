#!/usr/bin/env python3
"""Recompute conditional mutual-information contributions by exact isomorphism class, AH.7.18."""
from __future__ import annotations
import argparse,hashlib,json,math
from collections import defaultdict
from pathlib import Path

EXPECTED={
 "ah71":"42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87",
 "ab":"52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1",
 "ah716":"b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206",
 "ah717":"68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c",
 "ah78":"ca7eeb385eedfdb04e4104ced3f0a8a5678086348b8f8a80cada5ba12fee050b",
}
GROUPS=("global","positive_local_MI_group","zero_local_MI_complement")
HOLONOMIES=("{1,4}","{2,3}")

def load_json(path,key):
    raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
    if digest!=EXPECTED[key]:raise ValueError(f"SHA-256 mismatch {key}: {digest}")
    return json.loads(raw)

def signature(item):
    return {"rows":int(item["rows"]),"columns":int(item["columns"]),"edges":int(item["edges"]),
      "row_degree_histogram":[[int(a),int(b)] for a,b in item["row_degree_histogram"]],
      "column_degree_histogram":[[int(a),int(b)] for a,b in item["column_degree_histogram"]],
      "coefficient_histogram":[int(x) for x in item["coefficient_histogram"]]}

def signature_hash(sig):
    return hashlib.sha256(json.dumps(sig,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def matrix_from_component(item):
    matrix=[[0,0] for _ in range(30)];seen=set()
    for idx,value in item.get("cells",[]):
        idx=int(idx);value=int(value)
        if not 0<=idx<60 or idx in seen or value<=0:raise ValueError("invalid sparse C8 cell")
        seen.add(idx);matrix[idx//2][idx%2]=value
    c8=int(item["C8_total"])
    if sum(map(sum,matrix))!=4*c8:raise ValueError("C8 matrix total mismatch")
    return matrix

def mi_matrix(matrix):
    total=sum(map(sum,matrix))
    if not total:return 0.0
    rows=[sum(row) for row in matrix];cols=[sum(matrix[w][h] for w in range(30)) for h in range(2)]
    def H(values):
        s=sum(values)
        return -sum((v/s)*math.log2(v/s) for v in values if v>0) if s else 0.0
    return H(rows)+H(cols)-H([v for row in matrix for v in row])

def decompose_group(classes,h):
    total=sum(c["multiplicity"]*sum(row[h] for row in c["matrix"]) for c in classes)
    if total<=0:
        return {"raw_decompositions":0,"I_W_C_given_h_bits":0.0,"class_contributions":[],
          "d8_contributions":[0.0]*30,"positive_cell_mass_bits":0.0,"negative_cell_mass_bits":0.0}
    row_totals=[sum(c["multiplicity"]*c["matrix"][w][h] for c in classes) for w in range(30)]
    records=[];d8_totals=[0.0]*30;mi=0.0;positive_mass=0.0;negative_mass=0.0
    for c in classes:
        matrix=c["matrix"];mult=c["multiplicity"]
        col_per_component=sum(row[h] for row in matrix)
        per_cell=[];class_cell=[];pos=neg=0.0
        for w in range(30):
            n=matrix[w][h]
            if n>0 and row_totals[w]>0 and col_per_component>0:
                term=(n/total)*math.log2((n*total)/(row_totals[w]*col_per_component))
            else:term=0.0
            per_cell.append(term);class_term=mult*term;class_cell.append(class_term)
            d8_totals[w]+=class_term;pos+=max(class_term,0.0);neg+=min(class_term,0.0)
        per_component=sum(per_cell);class_total=sum(class_cell)
        if per_component < -1e-12 or class_total < -1e-12:
            raise ValueError("negative class KL sum beyond floating tolerance")
        mi+=class_total;positive_mass+=pos;negative_mass+=neg
        records.append({"profile_id":c["profile_id"],"exact_class_label":c["exact_class_label"],
          "class_type":c["class_type"],"multiplicity":mult,"C8_total_per_component":c["C8_total"],
          "per_component_KL_bits":per_component,"class_total_KL_bits":class_total,
          "class_positive_cell_mass_bits":pos,"class_negative_cell_mass_bits":neg,
          "class_net_cell_mass_bits":pos+neg,
          "per_component_KL_by_D8_bits":per_cell,"class_total_KL_by_D8_bits":class_cell})
    if abs(sum(d8_totals)-mi)>1e-12:raise ValueError("D8/class contribution reconciliation failure")
    return {"raw_decompositions":total,"I_W_C_given_h_bits":mi,"class_contributions":records,
      "d8_contributions":d8_totals,"positive_cell_mass_bits":positive_mass,
      "negative_cell_mass_bits":negative_mass}

def prepare_classes(ah71,ab,ah716,ah717):
    if ah71.get("status")!="passed" or len(ah71.get("joint_by_component_decompositions",[]))!=35294:raise ValueError("AH.7.1 invalid")
    if ab.get("status")!="passed" or ab.get("components")!=40709:raise ValueError("583-AB invalid")
    if ah716.get("status")!="validated" or ah717.get("status")!="validated":raise ValueError("AH.7.16/AH.7.17 invalid")
    digest_meta={}
    for p in ah716["repeated_profile_to_CU_cohort"]:
        digest_meta[p["signature_sha256"]]={"profile_id":p["profile_id"],"exact_class_label":f"CU-cohort-{p['cohort']:02d}","class_type":"repeated_VF2_class"}
    for p in ah716["singleton_profile_classes"]:
        digest_meta[p["signature_sha256"]]={"profile_id":p["profile_id"],"exact_class_label":f"CU-singleton-profile-{p['profile_id']}","class_type":"singleton_WL_class"}
    if len(digest_meta)!=26:raise ValueError("exact class map mismatch")
    root_digest={}
    for item in ab["components_data"]:
        root=item["root"];digest=signature_hash(signature(item))
        if root in root_digest or digest not in digest_meta:raise ValueError("invalid AB root/profile")
        root_digest[root]=digest
    class_members=defaultdict(list)
    for item in ah71["joint_by_component_decompositions"]:
        root=item["component_root"]
        if root not in root_digest:raise ValueError("AH.7.1 root absent from AB")
        digest=root_digest[root];matrix=matrix_from_component(item)
        class_members[digest].append({"root":root,"C8_total":item["C8_total"],"matrix":matrix})
    uniform_reference={x["profile_id"]:x for x in ah717["class_C8_matrices"]}
    classes=[]
    for digest,meta in digest_meta.items():
        members=class_members.get(digest,[])
        if not members:continue
        hashes={hashlib.sha256(json.dumps({"C8_total":m["C8_total"],"cells":[[w*2+h,v] for w,row in enumerate(m["matrix"]) for h,v in enumerate(row) if v]},separators=(",",":")).encode()).hexdigest() for m in members}
        if len(hashes)!=1:raise ValueError("matrix nonuniform within exact class")
        ref=uniform_reference.get(meta["profile_id"])
        if not ref or ref["exact_class_label"]!=meta["exact_class_label"] or ref["matrix_sha256"] not in hashes:raise ValueError("AH.7.17 matrix hash mismatch")
        c8vals={m["C8_total"] for m in members}
        if len(c8vals)!=1:raise ValueError("C8_total varies within exact class")
        matrix=members[0]["matrix"];local_mi=mi_matrix(matrix)
        classes.append({**meta,"signature_sha256":digest,"multiplicity":len(members),
          "C8_total":next(iter(c8vals)),"matrix":matrix,"local_MI_bits":local_mi,
          "roots":sorted(m["root"] for m in members)})
    if len(classes)!=25 or sum(c["multiplicity"] for c in classes)!=35294:raise ValueError("path-bearing class partition mismatch")
    if sum(c["multiplicity"] for c in classes if sum(map(sum,c["matrix"]))>0)!=20909:raise ValueError("positive C8 component count mismatch")
    return classes

def analyze(ah71,ab,ah716,ah717,ah78):
    if ah78.get("status")!="validated":raise ValueError("AH.7.8 reference invalid")
    classes=prepare_classes(ah71,ab,ah716,ah717)
    positive=[c for c in classes if sum(map(sum,c["matrix"]))>0 and c["local_MI_bits"]>1e-15]
    zero=[c for c in classes if sum(map(sum,c["matrix"]))>0 and c["local_MI_bits"]<=1e-15]
    global_classes=[c for c in classes if sum(map(sum,c["matrix"]))>0]
    group_map={"global":global_classes,"positive_local_MI_group":positive,"zero_local_MI_complement":zero}
    results={}
    for group,selected in group_map.items():
        ref=ah78["groups"][group]
        component_count=sum(c["multiplicity"] for c in selected)
        if component_count!=ref["component_count"]:raise ValueError(f"component count mismatch {group}")
        total_all=sum(c["multiplicity"]*sum(map(sum,c["matrix"])) for c in selected)
        holonomy={}
        class_totals={}
        for h,label in enumerate(HOLONOMIES):
            dec=decompose_group(selected,h)
            ref_h=next(x for x in ref["holonomy_strata"] if x["holonomy"]==label)
            if dec["raw_decompositions"]!=ref_h["raw_decompositions"]:raise ValueError(f"raw mass mismatch {group}/{label}")
            if abs(dec["I_W_C_given_h_bits"]-ref_h["I_W_C_given_h_bits"])>1e-12:raise ValueError(f"MI_h mismatch {group}/{label}")
            ref_d8={x["class_index"]:x["KL_contribution_bits"] for x in ref_h["d8_contributions"]}
            for w,value in enumerate(dec["d8_contributions"]):
                if abs(value-ref_d8.get(w,0.0))>1e-12:raise ValueError(f"D8 KL mismatch {group}/{label}/w={w}")
            holonomy[label]=dec
            for rec in dec["class_contributions"]:
                p=class_totals.setdefault(rec["profile_id"],{"profile_id":rec["profile_id"],
                  "exact_class_label":rec["exact_class_label"],"class_type":rec["class_type"],
                  "multiplicity":rec["multiplicity"],"C8_total_per_component":rec["C8_total_per_component"],
                  "per_holonomy":{},"weighted_class_total_KL_bits":0.0,
                  "weighted_per_component_KL_bits":0.0,"weighted_positive_cell_mass_bits":0.0,
                  "weighted_negative_cell_mass_bits":0.0})
                p["per_holonomy"][label]=rec
                ph=dec["raw_decompositions"]/total_all if total_all else 0.0
                p["weighted_class_total_KL_bits"]+=ph*rec["class_total_KL_bits"]
                p["weighted_per_component_KL_bits"]+=ph*rec["per_component_KL_bits"]
                p["weighted_positive_cell_mass_bits"]+=ph*rec["class_positive_cell_mass_bits"]
                p["weighted_negative_cell_mass_bits"]+=ph*rec["class_negative_cell_mass_bits"]
        weighted_mi=sum(holonomy[label]["raw_decompositions"]/total_all*holonomy[label]["I_W_C_given_h_bits"] for label in HOLONOMIES) if total_all else 0.0
        if abs(weighted_mi-ref["I_W_C_given_H_bits"])>1e-12:raise ValueError(f"weighted MI mismatch {group}")
        ranked=list(class_totals.values())
        if abs(sum(x["weighted_class_total_KL_bits"] for x in ranked)-weighted_mi)>1e-12:raise ValueError("class total weighted KL does not sum to I(W;C|H)")
        for x in ranked:
            x["net_weighted_cell_mass_bits"]=x["weighted_positive_cell_mass_bits"]+x["weighted_negative_cell_mass_bits"]
            x["share_of_I_W_C_given_H"]=x["weighted_class_total_KL_bits"]/weighted_mi if weighted_mi else None
        by_total=sorted(ranked,key=lambda x:(-x["weighted_class_total_KL_bits"],x["profile_id"]))
        by_per_component=sorted(ranked,key=lambda x:(-x["weighted_per_component_KL_bits"],x["profile_id"]))
        results[group]={"component_count":component_count,"exact_class_count":len(selected),
          "raw_decompositions_total":total_all,"I_W_C_given_H_bits":weighted_mi,
          "holonomy_strata":holonomy,"class_contributions_ranked_by_total":by_total,
          "class_contributions_ranked_per_component":by_per_component,
          "top10_by_class_total":[{k:v for k,v in x.items() if k!="per_holonomy"} for x in by_total[:10]],
          "top10_per_component":[{k:v for k,v in x.items() if k!="per_holonomy"} for x in by_per_component[:10]]}
    return {"status":"validated","sources":{
      "AH.7.1":"run 49803451685 / artifact 17008002286 / JSON SHA-256 "+EXPECTED["ah71"],
      "583-AB":"run 49766437176 / artifact 16981704053 / JSON SHA-256 "+EXPECTED["ab"],
      "AH.7.16":"run 49910985832 / artifact 17051836325 / JSON SHA-256 "+EXPECTED["ah716"],
      "AH.7.17":"run 49911648969 / artifact 17050673060 / JSON SHA-256 "+EXPECTED["ah717"],
      "AH.7.8":"run 49905354852 / artifact 17049086470 / JSON SHA-256 "+EXPECTED["ah78"]},
      "formula":"Class-total contribution is multiplicity times the common per-component contribution. Weighted across H using raw-decomposition mass p(h); signed cell terms retained.",
      "class_partition":{"path_bearing_classes":len(classes),"positive_C8_classes":len(global_classes),
        "positive_local_MI_classes":len(positive),"zero_local_MI_classes":len(zero),
        "components_positive_C8":sum(c["multiplicity"] for c in global_classes),
        "components_positive_local_MI":sum(c["multiplicity"] for c in positive),
        "components_zero_local_MI":sum(c["multiplicity"] for c in zero)},
      "groups":results,
      "interpretation_limit":"Exact algebraic decomposition of a finite weighted census by exact labelled-graph isomorphism class; no IID inference, significance, causality, or topological invariance."}

def main():
    p=argparse.ArgumentParser()
    for n in ("ah71","ab","ah716","ah717","ah78"):p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    d=analyze(*(load_json(getattr(a,n),n) for n in ("ah71","ab","ah716","ah717","ah78")))
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":d["status"],"partition":d["class_partition"],
      "MI":{"global":d["groups"]["global"]["I_W_C_given_H_bits"],
            "positive":d["groups"]["positive_local_MI_group"]["I_W_C_given_H_bits"],
            "zero":d["groups"]["zero_local_MI_complement"]["I_W_C_given_H_bits"]}},sort_keys=True))
if __name__=="__main__":main()
