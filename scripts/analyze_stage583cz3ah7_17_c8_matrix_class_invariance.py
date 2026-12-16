#!/usr/bin/env python3
"""Verify C8 matrix invariance within exact graph-isomorphism classes and top-10 tie-breaking, AH.7.17."""
from __future__ import annotations
import argparse,hashlib,json
from collections import defaultdict
from pathlib import Path

EXPECTED={
 "ah71":"42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87",
 "ab":"52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1",
 "ah716":"b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206",
 "ah713":"cc77968ce06604724bfedbd9e044629ec8ae18fe020dd70f37c41b25a00e9e1d",
}
GROUPS=("global","positive_local_MI_group","zero_local_MI_complement")
SIGNS=("positive","negative_absolute")
DIRECTIONS=("H_1_4_excess","H_2_3_excess")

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

def matrix_signature(item):
    root=item.get("component_root")
    c8=item.get("C8_total")
    if type(root)is not int or type(c8)is not int or c8<0:raise ValueError("invalid component root/C8")
    cells=[];seen=set()
    for cell in item.get("cells",[]):
        if not isinstance(cell,list) or len(cell)!=2:raise ValueError("invalid sparse cell")
        idx=int(cell[0]);value=int(cell[1])
        if not 0<=idx<60 or idx in seen or value<=0:raise ValueError("invalid/duplicate sparse cell")
        seen.add(idx);cells.append((idx,value))
    cells=tuple(sorted(cells))
    if sum(v for _,v in cells)!=4*c8:raise ValueError(f"C8 matrix sum mismatch for root {root}")
    payload={"C8_total":c8,"cells":[[i,v] for i,v in cells]}
    return payload,hashlib.sha256(json.dumps(payload,separators=(",",":")).encode()).hexdigest()

def is_prefix(selected,all_roots):
    return sorted(selected)==sorted(all_roots)[:len(selected)]

def analyze(ah71,ab,ah716,ah713):
    if ah71.get("status")!="passed" or len(ah71.get("joint_by_component_decompositions",[]))!=35294:
        raise ValueError("AH.7.1 universe invalid")
    if ab.get("status")!="passed" or ab.get("components")!=40709 or len(ab.get("components_data",[]))!=40709:
        raise ValueError("583-AB universe invalid")
    if ah716.get("status")!="validated" or ah713.get("status")!="validated":
        raise ValueError("AH.7.13/AH.7.16 artifacts invalid")
    digest_to_class={}
    for p in ah716.get("repeated_profile_to_CU_cohort",[]):
        digest=p["signature_sha256"]
        digest_to_class[digest]={"profile_id":p["profile_id"],"class_type":"repeated_VF2_class",
          "exact_class_label":f"CU-cohort-{int(p['cohort']):02d}"}
    for p in ah716.get("singleton_profile_classes",[]):
        digest=p["signature_sha256"]
        digest_to_class[digest]={"profile_id":p["profile_id"],"class_type":"singleton_WL_class",
          "exact_class_label":f"CU-singleton-profile-{p['profile_id']}"}
    if len(digest_to_class)!=26:raise ValueError("AH.7.16 exact class map is not 26")

    root_digest={};profile_roots=defaultdict(list);profile_class={}
    ab_roots=set()
    for item in ab["components_data"]:
        root=item["root"]
        if root in ab_roots:raise ValueError("duplicate 583-AB root")
        ab_roots.add(root);digest=signature_hash(signature(item))
        if digest not in digest_to_class:raise ValueError("AB profile absent from AH.7.16 bijection")
        root_digest[root]=digest;profile_class[digest]=digest_to_class[digest]
    components=ah71["joint_by_component_decompositions"]
    if len({x["component_root"] for x in components})!=35294:raise ValueError("duplicate AH.7.1 roots")
    if not {x["component_root"] for x in components}.issubset(ab_roots):raise ValueError("AH.7.1/AB crosswalk missing root")
    matrices=defaultdict(dict);profile_roots=defaultdict(list)
    for item in components:
        root=item["component_root"];digest=root_digest[root]
        profile_roots[digest].append(root)
        payload,mhash=matrix_signature(item)
        matrices[digest].setdefault(mhash,{"payload":payload,"roots":[]})
        matrices[digest][mhash]["roots"].append(root)
    if len(profile_roots)!=25 or sum(map(len,profile_roots.values()))!=35294:
        raise ValueError("AH.7.1 path-bearing profile coverage mismatch")

    class_matrix=[]
    total_pairwise=0
    for digest in sorted(digest_to_class):
        meta=digest_to_class[digest];roots=sorted(profile_roots.get(digest,[]));variants=matrices.get(digest,{})
        if not roots:
            class_matrix.append({**meta,"components_with_paths":0,"distinct_C8_matrices":0,"uniform":None,
              "C8_total":None,"nonzero_cells":None,"matrix_sha256":None,"within_class_pairwise_comparisons":0})
            continue
        if len(variants)!=1:raise ValueError(f"C8 matrix not invariant within exact class {meta['exact_class_label']}: {len(variants)} variants")
        variant=next(iter(variants.values()));payload=variant["payload"]
        pairs=len(roots)*(len(roots)-1)//2;total_pairwise+=pairs
        class_matrix.append({**meta,"components_with_paths":len(roots),"distinct_C8_matrices":1,"uniform":True,
          "C8_total":payload["C8_total"],"nonzero_cells":len(payload["cells"]),
          "matrix_sha256":next(iter(variants)),"within_class_pairwise_comparisons":pairs,
          "smallest_root":roots[0],"largest_root":roots[-1]})

    tie_audit={}
    for group in GROUPS:
        tie_audit[group]={}
        for sign in SIGNS:
            tie_audit[group][sign]={}
            for direction in DIRECTIONS:
                obj=ah713["groups"][group][sign][direction]
                checks=selected_roots=0;failures=[]
                for cls in obj.get("eligible_classes",[]):
                    by_digest=defaultdict(list)
                    for root in cls.get("top10_roots",[]):
                        if root not in root_digest:raise ValueError("top-10 root absent from AB crosswalk")
                        by_digest[root_digest[root]].append(root);selected_roots+=1
                    for digest,selected in by_digest.items():
                        checks+=1
                        if not is_prefix(selected,profile_roots[digest]):
                            failures.append({"canonical_word":cls["canonical_word"],
                              "profile_id":digest_to_class[digest]["profile_id"],
                              "selected_roots":sorted(selected),
                              "expected_prefix":sorted(profile_roots[digest])[:len(selected)]})
                if failures:raise ValueError(f"top-10 selections not root-prefix tie breaks: {failures[:3]}")
                tie_audit[group][sign][direction]={"eligible_D8_classes":obj["eligible_class_count"],
                  "profile_prefix_checks":checks,"selected_root_entries":selected_roots,"failed_prefix_checks":0}
    return {"status":"validated","sources":{
      "AH.7.1":"run 49803451685 / artifact 17008002286 / JSON SHA-256 "+EXPECTED["ah71"],
      "583-AB":"run 49766437176 / artifact 16981704053 / JSON SHA-256 "+EXPECTED["ab"],
      "AH.7.16":"run 49910985832 / artifact 17051836325 / JSON SHA-256 "+EXPECTED["ah716"],
      "AH.7.13":"run 49908566904 / artifact 17050436602 / JSON SHA-256 "+EXPECTED["ah713"]},
      "coverage":{"components":35294,"classes_with_paths":25,"classes_global":26,
        "uniform_C8_matrix_classes_with_paths":sum(x["uniform"] is True for x in class_matrix),
        "components_with_paths":sum(x["components_with_paths"] for x in class_matrix),
        "within_class_pairwise_matrix_comparisons":total_pairwise,
        "max_distinct_matrices_per_class":max(x["distinct_C8_matrices"] for x in class_matrix if x["distinct_C8_matrices"]>0)},
      "class_C8_matrices":class_matrix,"top10_tie_break_audit":tie_audit,
      "mathematical_consequence":"Within an exact labelled-graph isomorphism class, identical 30x2 C8 matrices imply identical componentwise KL cell terms when computed with the same global margins. Top-10 truncation can therefore select only a root-ordered prefix of tied members.",
      "interpretation_correction":"Root-level top-1/top-5/top-10 recurrence in AH.7.13-AH.7.15 is tie-break-sensitive within repeated exact classes and must not be interpreted as individual component dominance. The appropriate ranking unit is the exact isomorphism class; distinguish per-component score from class-total score (multiplicity times per-component score).",
      "interpretation_limit":"Finite-census exact equality of componentwise C8 matrices and deterministic ranking tie-break audit; no matrix equivalence under arbitrary basis changes, nonlinear conjugacy, geometric equivalence, or topological invariant is implied."}

def main():
    p=argparse.ArgumentParser()
    for name in ("ah71","ab","ah716","ah713"):p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    d=analyze(*(load_json(getattr(a,n),n) for n in ("ah71","ab","ah716","ah713")))
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":d["status"],"coverage":d["coverage"],"tie_break_audit":d["top10_tie_break_audit"]},sort_keys=True))
if __name__=="__main__":main()
