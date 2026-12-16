#!/usr/bin/env python3
"""Certify bijection between 583-AB exact signatures and 583-CU exact isomorphism classes, AH.7.16."""
from __future__ import annotations
import argparse,hashlib,json
from collections import Counter
from pathlib import Path

EXPECTED_AB="52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1"
EXPECTED_AH715="882edc472171568abe67f72651e326987ced5b0799ff0b8d7e2e7fdc02f415cf"
CU_RUN=49720789983;CU_ARTIFACT=16964402440
CU_ZIP_SHA="5b885d248946bf14b150ba1aba149f964647340d0f15c772fbb5c9dde2b59390"
SOURCE_SHA="819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533"
EQUATIONS_SHA="ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215"

def load_json(path,expected=None):
    raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
    if expected and digest!=expected:raise ValueError(f"SHA-256 mismatch for {path}: {digest}")
    return json.loads(raw),digest

def signature(item):
    return {
      "rows":int(item["rows"]),"columns":int(item["columns"]),"edges":int(item["edges"]),
      "row_degree_histogram":[[int(a),int(b)] for a,b in item["row_degree_histogram"]],
      "column_degree_histogram":[[int(a),int(b)] for a,b in item["column_degree_histogram"]],
      "coefficient_histogram":[int(x) for x in item["coefficient_histogram"]]}

def signature_hash(sig):
    return hashlib.sha256(json.dumps(sig,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def map_profiles_to_cohorts(grouped,cohorts):
    cu_by_key={}
    for row in cohorts:
        if not isinstance(row,list) or len(row)!=5:raise ValueError("invalid CU cohort summary row")
        cohort,rows,cols,count,witnesses=map(int,row);key=(rows,cols,count)
        if key in cu_by_key:raise ValueError("ambiguous repeated cohort key in CU certificate")
        if witnesses!=count-1:raise ValueError("unexpected number of positive VF2 witnesses in cohort")
        cu_by_key[key]={"cohort":cohort,"rows":rows,"columns":cols,"components":count,"positive_witnesses":witnesses}
    repeated_map=[];matched_keys=set();singleton_profiles=[]
    for digest,p in grouped.items():
        sig=p["signature"];key=(sig["rows"],sig["columns"],p["multiplicity"])
        if p["multiplicity"]>1:
            if key not in cu_by_key:raise ValueError(f"583-AB repeated profile not matched to CU cohort: {key}")
            if key in matched_keys:raise ValueError("two AB profiles map to same CU cohort")
            matched_keys.add(key)
            repeated_map.append({"profile_id":p["profile_id"],"signature_sha256":digest,
              "cohort":cu_by_key[key]["cohort"],"rows":key[0],"columns":key[1],"multiplicity":key[2],
              "positive_vf2_witnesses":cu_by_key[key]["positive_witnesses"]})
        else:
            if len(p["roots"])!=1:raise ValueError("singleton profile must contain exactly one root")
            singleton_profiles.append({"profile_id":p["profile_id"],"signature_sha256":digest,
              "component_root":p["roots"][0],"rows":sig["rows"],"columns":sig["columns"],"edges":sig["edges"]})
    if len(repeated_map)!=len(cohorts) or len(matched_keys)!=len(cohorts):
        raise ValueError("AB repeated profiles do not biject with CU repeated cohorts")
    return repeated_map,singleton_profiles

def certify_partition(ab,cu,ah715):
    if ab.get("status")!="passed" or ab.get("components")!=40709 or ab.get("edge_total")!=2984225:
        raise ValueError("583-AB census invalid")
    if cu.get("status")!="passed" or cu.get("ci_run_id")!=CU_RUN or cu.get("artifact_id")!=CU_ARTIFACT:
        raise ValueError("583-CU certificate identity mismatch")
    if cu.get("artifact_zip_sha256")!=CU_ZIP_SHA or cu.get("source_input_sha256")!=SOURCE_SHA or cu.get("equations_compressed_sha256")!=EQUATIONS_SHA:
        raise ValueError("583-CU source/artifact digest mismatch")
    if cu.get("component_count")!=647441 or cu.get("nontrivial_component_count")!=40709:
        raise ValueError("583-CU component universe mismatch")
    if cu.get("exact_isomorphism_classes_found_global")!=26 or cu.get("repeated_cohort_exact_classes_found")!=22 or cu.get("singleton_wl_fingerprint_classes")!=4:
        raise ValueError("583-CU exact class count mismatch")
    if cu.get("repeated_wl_components_total")!=40705 or cu.get("components_processed")!=40705:
        raise ValueError("583-CU repeated cohort coverage mismatch")
    if cu.get("pairwise_comparisons")!=40683 or cu.get("pairwise_isomorphic_comparisons")!=40683 or cu.get("pairwise_nonisomorphic_comparisons")!=0:
        raise ValueError("583-CU VF2 comparison totals mismatch")
    if cu.get("witness_count")!=40683 or cu.get("verified_witness_bijections")!=40683:
        raise ValueError("583-CU witness totals mismatch")

    data=ab.get("components_data",[])
    if len(data)!=40709:raise ValueError("583-AB component data coverage mismatch")
    grouped={}
    roots=set()
    for item in data:
        root=item.get("root")
        if type(root)is not int or root in roots:raise ValueError("duplicate/invalid AB root")
        roots.add(root);sig=signature(item);digest=signature_hash(sig)
        grouped.setdefault(digest,{"signature":sig,"roots":[]})
        grouped[digest]["roots"].append(root)
    if len(grouped)!=26:raise ValueError("583-AB profile count is not 26")
    for digest,profile in grouped.items():
        profile["multiplicity"]=len(profile["roots"])
        profile["profile_id"]=None
    ordered=sorted(grouped)
    for i,digest in enumerate(ordered,1):grouped[digest]["profile_id"]=f"P{i:02d}"
    multiset=Counter(x["multiplicity"] for x in grouped.values())
    if sum(multiset.values())!=26 or sum(k*v for k,v in multiset.items())!=40709:
        raise ValueError("583-AB profile multiplicities do not partition components")
    if multiset[1]!=4 or sum(v for k,v in multiset.items() if k>1)!=22:
        raise ValueError("583-AB singleton/repeated profile split mismatch")

    cohorts=cu.get("cohort_summary",[])
    if len(cohorts)!=22:raise ValueError("583-CU repeated cohort summary count mismatch")
    repeated_map,singleton_profiles=map_profiles_to_cohorts(grouped,cohorts)
    if len(repeated_map)!=22 or len(singleton_profiles)!=4:
        raise ValueError("AB-to-CU class bijection incomplete")
    if len(ah715.get("groups",{}))!=3:raise ValueError("AH.7.15 result missing groups")
    expected_profiles=set(ordered)
    ah715_profiles=set()
    recurrence_map={}
    for group,g in ah715["groups"].items():
        recurrence_map[group]={}
        for sign,sg in g.items():
            recurrence_map[group][sign]={}
            for direction,r in sg.items():
                profiles=r.get("profile_cohorts",[])
                digests={p["signature_sha256"] for p in profiles}
                if digests!=expected_profiles:raise ValueError(f"AH.7.15 profile partition mismatch in {group}/{sign}/{direction}")
                if len(profiles)!=26:raise ValueError("AH.7.15 must have 26 profiles in every slice")
                recurrence_map[group][sign][direction]=[
                  {"profile_id":p["profile_id"],"exact_class_type":"repeated_VF2_class" if p["multiplicity_583AB"]>1 else "singleton_WL_class",
                   "exact_class_label":next((f"CU-cohort-{x['cohort']:02d}" for x in repeated_map if x["profile_id"]==p["profile_id"]),
                     f"CU-singleton-profile-{p['profile_id']}"),
                   "components_with_paths":p["components_with_paths_AH71"],
                   "top1_appearances":p["top1_appearances"],"top5_appearances":p["top5_appearances"],
                   "top10_appearances":p["top10_appearances"],
                   "components_ever_top10":p["components_ever_top10"]}
                  for p in profiles]
    # Every exact CU class is contained in one invariant profile. Both partitions have 26 nonempty blocks.
    proof={
      "signature_is_isomorphism_invariant":True,
      "AB_profile_count":26,"CU_exact_isomorphism_class_count":26,
      "repeated_profile_to_VF2_cohort_bijection":len(repeated_map)==22,
      "singleton_profile_to_singleton_WL_class_bijection":len(singleton_profiles)==4,
      "logic":"The 583-AB signature is invariant under side-preserving F5-edge-labelled graph isomorphism. Thus each CU exact class lies in one AB profile. Both partitions cover the same 40,709 components and have 26 nonempty blocks; the induced surjection between their 26 blocks is therefore bijective.",
      "scope":"Exact isomorphism of bipartite incidence graphs preserving sides and F5 edge labels only."}
    return {"status":"validated","sources":{
      "583-AB":{"components":40709,"profiles":26,"JSON_SHA256":EXPECTED_AB},
      "583-CU":{"run_id":CU_RUN,"artifact_id":CU_ARTIFACT,"ZIP_SHA256":CU_ZIP_SHA,"exact_classes":26,
        "repeated_classes":22,"singleton_classes":4,"VF2_positive_comparisons":40683},
      "AH.7.15":{"JSON_SHA256":EXPECTED_AH715}},
      "partition_proof":proof,
      "crosswalk":{"AB_components":40709,"AB_profiles":26,"matched_repeated_profiles":len(repeated_map),
        "singleton_profiles":len(singleton_profiles),"CU_repeated_cohorts":22,"CU_singleton_classes":4},
      "repeated_profile_to_CU_cohort":sorted(repeated_map,key=lambda x:x["cohort"]),
      "singleton_profile_classes":sorted(singleton_profiles,key=lambda x:x["profile_id"]),
      "AH7_15_recurrence_by_exact_isomorphism_class":recurrence_map,
      "interpretation_limit":"AH.7.15 profile recurrence can now be indexed by exact labelled-graph isomorphism classes via the partition bijection. No matrix equivalence, nonlinear conjugacy, geometric equivalence, or Borromean-link topological invariant is implied."}

def main():
    p=argparse.ArgumentParser();p.add_argument("--ab",type=Path,required=True);p.add_argument("--cu",type=Path,required=True)
    p.add_argument("--ah715",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    ab,ab_sha=load_json(a.ab,EXPECTED_AB);ah715,ah715_sha=load_json(a.ah715,EXPECTED_AH715);cu,cu_sha=load_json(a.cu)
    d=certify_partition(ab,cu,ah715);d["sources"]["583-AB"]["JSON_SHA256"]=ab_sha;d["sources"]["AH.7.15"]["JSON_SHA256"]=ah715_sha
    d["sources"]["583-CU"]["certificate_file_SHA256"]=cu_sha
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":d["status"],"crosswalk":d["crosswalk"],"proof":d["partition_proof"]},sort_keys=True))
if __name__=="__main__":main()
