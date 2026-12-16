#!/usr/bin/env python3
"""Aggregate AH.7.13 component recurrence by exact 583-AB structural profile, AH.7.15."""
from __future__ import annotations
import argparse,hashlib,json,math
from collections import Counter,defaultdict
from pathlib import Path

EXPECTED={
 "ah71":"42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87",
 "ab":"52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1",
 "ah713":"cc77968ce06604724bfedbd9e044629ec8ae18fe020dd70f37c41b25a00e9e1d",
}
GROUPS=("global","positive_local_MI_group","zero_local_MI_complement")
SIGNS=("positive","negative_absolute")
DIRECTIONS=("H_1_4_excess","H_2_3_excess")
OUTCOMES=("classes_top1","classes_top5","classes_top10")

def canonical_signature(item):
    payload={
      "rows":int(item["rows"]),"columns":int(item["columns"]),"edges":int(item["edges"]),
      "row_degree_histogram":[[int(a),int(b)] for a,b in item["row_degree_histogram"]],
      "column_degree_histogram":[[int(a),int(b)] for a,b in item["column_degree_histogram"]],
      "coefficient_histogram":[int(x) for x in item["coefficient_histogram"]]}
    raw=json.dumps(payload,sort_keys=True,separators=(",",":"))
    return payload,hashlib.sha256(raw.encode()).hexdigest()

def recurrence_counts(ah713,group,sign,direction):
    obj=ah713["groups"][group][sign][direction]
    nclasses=int(obj["eligible_class_count"]);counts={}
    for rec in obj["root_recurrence"]:
        root=int(rec["component_root"])
        if root in counts:raise ValueError("duplicate root in recurrence table")
        counts[root]={k:int(rec[k]) for k in OUTCOMES}
    rebuilt={}
    for cls in obj["eligible_classes"]:
        for rank,root in enumerate(cls["top10_roots"],1):
            entry=rebuilt.setdefault(int(root),{k:0 for k in OUTCOMES})
            entry["classes_top1"]+=int(rank==1)
            entry["classes_top5"]+=int(rank<=5)
            entry["classes_top10"]+=1
    if rebuilt!=counts:raise ValueError("AH.7.13 recurrence does not reconcile with class lists")
    if any(v[k]>nclasses for v in counts.values() for k in OUTCOMES):raise ValueError("recurrence count exceeds eligible classes")
    return nclasses,counts

def aggregate_profile(profile,roots,c8_by_root,counts,nclasses,universe_size,total_appearances):
    records=[]
    for root in roots:
        c=counts.get(root,{k:0 for k in OUTCOMES})
        records.append({"component_root":root,"C8_total":c8_by_root[root],**c})
    count_hist=Counter(x["classes_top10"] for x in records)
    top1=sum(x["classes_top1"] for x in records)
    top5=sum(x["classes_top5"] for x in records)
    top10=sum(x["classes_top10"] for x in records)
    appeared=[x for x in records if x["classes_top10"]>0]
    c8_positive=sum(x["C8_total"]>0 for x in records)
    c8_zero=len(records)-c8_positive
    c8_sum=sum(x["C8_total"] for x in records)
    comp_share=len(records)/universe_size if universe_size else None
    top10_share=top10/total_appearances if total_appearances else None
    top1_total=sum(x["classes_top1"] for x in counts.values())
    top1_share=top1/top1_total if top1_total else None
    top10_enrichment=top10_share/comp_share if top10_share is not None and comp_share else None
    top1_enrichment=top1_share/comp_share if top1_share is not None and comp_share else None
    return {
      "profile_id":profile["profile_id"],"signature_sha256":profile["signature_sha256"],
      "signature":profile["signature"],"multiplicity_583AB":profile["multiplicity_583AB"],
      "components_with_paths_AH71":len(records),"components_C8_positive":c8_positive,"components_C8_zero":c8_zero,
      "C8_total_sum":c8_sum,"C8_total_median":median([x["C8_total"] for x in records]),
      "eligible_D8_class_count":nclasses,
      "top1_appearances":top1,"top5_appearances":top5,"top10_appearances":top10,
      "components_ever_top10":len(appeared),"fraction_components_ever_top10":len(appeared)/len(records) if records else None,
      "top10_appearances_per_component":top10/len(records) if records else None,
      "component_share_of_AH71_universe":comp_share,"share_of_all_top10_appearances":top10_share,
      "top10_enrichment_vs_component_share":top10_enrichment,
      "share_of_all_top1_appearances":top1_share,"top1_enrichment_vs_component_share":top1_enrichment,
      "top10_count_histogram_including_zeros":{str(k):count_hist[k] for k in sorted(count_hist)},
      "members_with_top10":sorted(appeared,key=lambda x:(-x["classes_top10"],-x["classes_top1"],x["component_root"]))}

def median(values):
    if not values:return None
    v=sorted(values);n=len(v)
    return v[n//2] if n%2 else (v[n//2-1]+v[n//2])/2

def analyze(ah71,ab,ah713):
    if ah71.get("status")!="passed" or ah713.get("status")!="validated":raise ValueError("unvalidated AH inputs")
    if ab.get("status")!="passed" or ab.get("components")!=40709:raise ValueError("unvalidated 583-AB input")
    ah_records=ah71.get("joint_by_component_decompositions",[])
    if len(ah_records)!=35294:raise ValueError("AH.7.1 component universe mismatch")
    c8_by_root={}
    for x in ah_records:
        root=x.get("component_root");c8=x.get("C8_total")
        if type(root)is not int or root in c8_by_root or type(c8)is not int or c8<0:raise ValueError("invalid AH.7.1 root/count")
        c8_by_root[root]=c8
    ab_records=ab.get("components_data",[])
    if len(ab_records)!=40709:raise ValueError("583-AB record count mismatch")
    root_profile={};profile_data={}
    for item in ab_records:
        root=item.get("root")
        if type(root)is not int or root in root_profile:raise ValueError("invalid/duplicate 583-AB root")
        signature,digest=canonical_signature(item)
        root_profile[root]=digest
        if digest not in profile_data:
            profile_data[digest]={"signature_sha256":digest,"signature":signature,"multiplicity_583AB":0}
        profile_data[digest]["multiplicity_583AB"]+=1
    if len(profile_data)!=26 or sum(x["multiplicity_583AB"] for x in profile_data.values())!=40709:
        raise ValueError("583-AB exact profile partition mismatch")
    roots_ah=set(c8_by_root);roots_ab=set(root_profile)
    if not roots_ah.issubset(roots_ab) or len(roots_ab-roots_ah)!=5415:raise ValueError("AH.7.1/583-AB crosswalk mismatch")
    # Stable human-readable profile labels from digest order.
    for i,digest in enumerate(sorted(profile_data),1):profile_data[digest]["profile_id"]=f"P{i:02d}"
    profile_roots=defaultdict(list)
    for root in roots_ah:profile_roots[root_profile[root]].append(root)
    if sum(map(len,profile_roots.values()))!=35294:raise ValueError("profile assignment lost roots")
    if sum(c>0 for c in c8_by_root.values())!=20909 or sum(c==0 for c in c8_by_root.values())!=14385:
        raise ValueError("AH.7.1 C8 partition mismatch")
    results={}
    for group in GROUPS:
        results[group]={}
        for sign in SIGNS:
            results[group][sign]={}
            for direction in DIRECTIONS:
                nclasses,counts=recurrence_counts(ah713,group,sign,direction)
                if not set(counts).issubset(roots_ah):raise ValueError("recurrence root outside AH.7.1 universe")
                total_top10=sum(x["classes_top10"] for x in counts.values())
                profiles=[]
                for digest,meta in profile_data.items():
                    profiles.append(aggregate_profile(meta,profile_roots.get(digest,[]),c8_by_root,counts,nclasses,
                      len(roots_ah),total_top10))
                profiles.sort(key=lambda x:(-x["top10_appearances"],-x["top1_appearances"],-x["components_ever_top10"],x["profile_id"]))
                results[group][sign][direction]={
                  "eligible_D8_class_count":nclasses,"total_top1_appearances":sum(x["classes_top1"] for x in counts.values()),
                  "total_top5_appearances":sum(x["classes_top5"] for x in counts.values()),
                  "total_top10_appearances":total_top10,
                  "profiles_with_path_components":sum(bool(x["components_with_paths_AH71"]) for x in profiles),
                  "profile_cohorts":profiles}
    return {"status":"validated","sources":{
      "AH.7.1":"run 49803451685 / artifact 17008002286 / JSON SHA-256 "+EXPECTED["ah71"],
      "583-AB":"run 49766437176 / artifact 16981704053 / JSON SHA-256 "+EXPECTED["ab"],
      "AH.7.13":"run 49908566904 / artifact 17050436602 / JSON SHA-256 "+EXPECTED["ah713"]},
      "crosswalk":{"AH71_roots":len(roots_ah),"AB_roots":len(roots_ab),"matched_roots":len(roots_ah&roots_ab),
        "AB_components_without_AH71_paths":len(roots_ab-roots_ah),"profile_count_583AB":len(profile_data),
        "profiles_with_AH71_paths":len(profile_roots),"components_with_paths":len(roots_ah),
        "C8_positive":sum(c>0 for c in c8_by_root.values()),"C8_zero":sum(c==0 for c in c8_by_root.values())},
      "profile_definition":"Exact tuple (rows, columns, edges, complete row-degree histogram, complete column-degree histogram, complete F5 coefficient histogram). Equality of this profile is not by itself an isomorphism certificate.",
      "groups":results,
      "interpretation_limit":"Descriptive recurrence aggregation by exact structural profiles in a finite census; top-10 truncated, no significance, IID inference, causality, or topological invariance."}

def load_json(path,key):
    raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
    if digest!=EXPECTED[key]:raise ValueError(f"SHA-256 mismatch for {key}: {digest}")
    return json.loads(raw)

def main():
    p=argparse.ArgumentParser();p.add_argument("--ah71",type=Path,required=True);p.add_argument("--ab",type=Path,required=True)
    p.add_argument("--ah713",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    d=analyze(load_json(a.ah71,"ah71"),load_json(a.ab,"ab"),load_json(a.ah713,"ah713"))
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":d["status"],"crosswalk":d["crosswalk"]},sort_keys=True))
if __name__=="__main__":main()
