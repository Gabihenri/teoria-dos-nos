#!/usr/bin/env python3
"""Separate exact-class raw mass from conditional KL intensity, AH.7.19."""
from __future__ import annotations
import argparse,hashlib,json,math
from collections import defaultdict
from pathlib import Path

EXPECTED={
 "ah71":"42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87",
 "ab":"52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1",
 "ah716":"b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206",
 "ah717":"68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c",
 "ah718":"840512bc5e79fc890e32fad98824cf0b88bf113e194addfd83cc25006edbd4f0",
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
        if not 0<=idx<60 or idx in seen or value<=0:raise ValueError("invalid C8 cell")
        seen.add(idx);matrix[idx//2][idx%2]=value
    if sum(map(sum,matrix))!=4*int(item["C8_total"]):raise ValueError("C8 matrix sum mismatch")
    return matrix

def prepare_classes(ah71,ab,ah716,ah717):
    digest_meta={}
    for p in ah716["repeated_profile_to_CU_cohort"]:
        digest_meta[p["signature_sha256"]]={"profile_id":p["profile_id"],"exact_class_label":f"CU-cohort-{p['cohort']:02d}","class_type":"repeated_VF2_class"}
    for p in ah716["singleton_profile_classes"]:
        digest_meta[p["signature_sha256"]]={"profile_id":p["profile_id"],"exact_class_label":f"CU-singleton-profile-{p['profile_id']}","class_type":"singleton_WL_class"}
    if len(digest_meta)!=26:raise ValueError("AH.7.16 class map invalid")
    root_digest={}
    for item in ab["components_data"]:
        root=item["root"];digest=signature_hash(signature(item))
        if root in root_digest or digest not in digest_meta:raise ValueError("AB root/profile mismatch")
        root_digest[root]=digest
    members=defaultdict(list)
    for item in ah71["joint_by_component_decompositions"]:
        root=item["component_root"]
        if root not in root_digest:raise ValueError("AH.7.1 root missing from AB")
        members[root_digest[root]].append((item,matrix_from_component(item)))
    matrix_refs={x["profile_id"]:x for x in ah717["class_C8_matrices"]}
    classes=[]
    for digest,meta in digest_meta.items():
        entries=members.get(digest,[])
        if not entries:continue
        hashes={hashlib.sha256(json.dumps({"C8_total":int(item["C8_total"]),
          "cells":[[w*2+h,v] for w,row in enumerate(mat) for h,v in enumerate(row) if v]},
          separators=(",",":")).encode()).hexdigest() for item,mat in entries}
        ref=matrix_refs.get(meta["profile_id"])
        if len(hashes)!=1 or not ref or ref["matrix_sha256"] not in hashes:
            raise ValueError("AH.7.17 matrix invariance mismatch")
        matrix=entries[0][1]
        if len({int(item["C8_total"]) for item,_ in entries})!=1:raise ValueError("C8 varies within class")
        classes.append({**meta,"multiplicity":len(entries),"matrix":matrix,"C8_total":int(entries[0][0]["C8_total"])})
    if len(classes)!=25:raise ValueError("path-bearing class count mismatch")
    return classes

def decompose_mass_divergence(classes,h):
    total=sum(c["multiplicity"]*sum(row[h] for row in c["matrix"]) for c in classes)
    if total<=0:return {"raw_decompositions":0,"class_mass_sum":0.0,"class_decompositions":[]}
    row_totals=[sum(c["multiplicity"]*c["matrix"][w][h] for c in classes) for w in range(30)]
    rows=[]
    for c in classes:
        col=sum(row[h] for row in c["matrix"])
        if col==0:
            mass=0.0;div=None;per_component=0.0;class_contribution=0.0
        else:
            per_component_mass=col/total
            mass=c["multiplicity"]*per_component_mass
            div=0.0
            for w in range(30):
                n=c["matrix"][w][h]
                if n:
                    p=n/col;q=row_totals[w]/total
                    if q<=0:raise ValueError("positive cell with zero marginal")
                    div+=p*math.log2(p/q)
            per_component=per_component_mass*div
            class_contribution=mass*div
        rows.append({"profile_id":c["profile_id"],"exact_class_label":c["exact_class_label"],
          "class_type":c["class_type"],"multiplicity":c["multiplicity"],
          "C8_total_per_component":c["C8_total"],"class_mass_share":mass,
          "per_component_mass_share":(col/total if col else 0.0),
          "divergence_intensity_bits":div,"per_component_KL_bits":per_component,
          "class_total_KL_bits":class_contribution})
    if abs(sum(x["class_mass_share"] for x in rows)-1.0)>1e-12:raise ValueError("class masses do not sum to one")
    return {"raw_decompositions":total,"class_mass_sum":sum(x["class_mass_share"] for x in rows),
      "divergence_mean_bits":sum(x["class_total_KL_bits"] for x in rows),
      "class_decompositions":rows}

def analyze(ah71,ab,ah716,ah717,ah718,ah78):
    if ah78.get("status")!="validated" or ah718.get("status")!="validated":raise ValueError("reference artifacts invalid")
    classes=prepare_classes(ah71,ab,ah716,ah717)
    positive=[c for c in classes if sum(map(sum,c["matrix"]))>0 and local_mi(c["matrix"])>1e-15]
    zero=[c for c in classes if sum(map(sum,c["matrix"]))>0 and local_mi(c["matrix"])<=1e-15]
    groups={"global":[c for c in classes if sum(map(sum,c["matrix"]))>0],
      "positive_local_MI_group":positive,"zero_local_MI_complement":zero}
    results={}
    for group,selected in groups.items():
        ref78=ah78["groups"][group];ref18=ah718["groups"][group]
        total_all=sum(c["multiplicity"]*sum(map(sum,c["matrix"])) for c in selected)
        by_h={}
        class_weighted={}
        for h,label in enumerate(HOLONOMIES):
            dec=decompose_mass_divergence(selected,h)
            ref_h=next(x for x in ref78["holonomy_strata"] if x["holonomy"]==label)
            ref18_h=ref18["holonomy_strata"][label]
            if dec["raw_decompositions"]!=ref_h["raw_decompositions"]:raise ValueError("raw mass mismatch")
            if abs(dec["divergence_mean_bits"]-ref_h["I_W_C_given_h_bits"])>1e-12:raise ValueError("mass-divergence sum mismatch with AH.7.8")
            ah718_by={x["profile_id"]:x for x in ref18_h["class_contributions"]}
            for rec in dec["class_decompositions"]:
                old=ah718_by[rec["profile_id"]]
                if abs(rec["class_total_KL_bits"]-old["class_total_KL_bits"])>1e-12:raise ValueError("class KL product mismatch with AH.7.18")
                if abs(rec["per_component_KL_bits"]-old["per_component_KL_bits"])>1e-12:raise ValueError("per-component KL product mismatch with AH.7.18")
                ph=dec["raw_decompositions"]/total_all if total_all else 0.0
                x=class_weighted.setdefault(rec["profile_id"],{"profile_id":rec["profile_id"],
                  "exact_class_label":rec["exact_class_label"],"class_type":rec["class_type"],
                  "multiplicity":rec["multiplicity"],"weighted_class_total_KL_bits":0.0,
                  "weighted_per_component_KL_bits":0.0})
                x["weighted_class_total_KL_bits"]+=ph*rec["class_total_KL_bits"]
                x["weighted_per_component_KL_bits"]+=ph*rec["per_component_KL_bits"]
            by_h[label]=dec
            by_h[label]["top_classes_by_mass"]=sorted(dec["class_decompositions"],key=lambda x:-x["class_mass_share"])[:10]
            by_h[label]["top_classes_by_divergence"]=sorted(
              [x for x in dec["class_decompositions"] if x["divergence_intensity_bits"] is not None],
              key=lambda x:-x["divergence_intensity_bits"])[:10]
            by_h[label]["top_classes_by_contribution"]=sorted(dec["class_decompositions"],key=lambda x:-x["class_total_KL_bits"])[:10]
        ranked=sorted(class_weighted.values(),key=lambda x:-x["weighted_class_total_KL_bits"])
        if abs(sum(x["weighted_class_total_KL_bits"] for x in ranked)-ref18["I_W_C_given_H_bits"])>1e-12:
            raise ValueError("weighted class contribution mismatch")
        results[group]={"component_count":ref18["component_count"],"class_count":ref18["exact_class_count"],
          "I_W_C_given_H_bits":ref18["I_W_C_given_H_bits"],"holonomy_strata":by_h,
          "weighted_class_contributions":ranked}
    return {"status":"validated","sources":{
      "AH.7.1":"run 49803451685 / artifact 17008002286 / JSON SHA-256 "+EXPECTED["ah71"],
      "583-AB":"run 49766437176 / artifact 16981704053 / JSON SHA-256 "+EXPECTED["ab"],
      "AH.7.16":"run 49910985832 / artifact 17051836325 / JSON SHA-256 "+EXPECTED["ah716"],
      "AH.7.17":"run 49911648969 / artifact 17050673060 / JSON SHA-256 "+EXPECTED["ah717"],
      "AH.7.18":"run 49912713256 / artifact 17052996168 / JSON SHA-256 "+EXPECTED["ah718"],
      "AH.7.8":"run 49905354852 / artifact 17049086470 / JSON SHA-256 "+EXPECTED["ah78"]},
      "identity":"Class-total KL = class mass share × conditional divergence intensity; per-component KL = per-component mass share × same divergence.",
      "groups":results,
      "interpretation_limit":"Exact algebraic mass-divergence decomposition of a finite empirical census; no IID inference, significance, causality, or topological invariance."}

def local_mi(matrix):
    total=sum(map(sum,matrix))
    if not total:return 0.0
    rows=[sum(row) for row in matrix];cols=[sum(matrix[w][h] for w in range(30)) for h in range(2)]
    def H(vals):
        s=sum(vals);return -sum((x/s)*math.log2(x/s) for x in vals if x) if s else 0.0
    return H(rows)+H(cols)-H([x for row in matrix for x in row])

def main():
    p=argparse.ArgumentParser()
    for n in ("ah71","ab","ah716","ah717","ah718","ah78"):p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    d=analyze(*(load_json(getattr(a,n),n) for n in ("ah71","ab","ah716","ah717","ah718","ah78")))
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":d["status"],"I_W_C_given_H_bits":{g:r["I_W_C_given_H_bits"] for g,r in d["groups"].items()}},sort_keys=True))
if __name__=="__main__":main()
