#!/usr/bin/env python3
"""Join AH.7.13 recurrence to exact 583-AB structural component invariants, AH.7.14."""
from __future__ import annotations
import argparse, hashlib, json, math
from pathlib import Path

EXPECTED_SHA={
 "ah71":"42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87",
 "ab":"52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1",
 "ah713":"cc77968ce06604724bfedbd9e044629ec8ae18fe020dd70f37c41b25a00e9e1d",
}
GROUPS=("global","positive_local_MI_group","zero_local_MI_complement")
SIGNS=("positive","negative_absolute")
DIRECTIONS=("H_1_4_excess","H_2_3_excess")
FEATURES=("C8_total","rows","columns","edges","vertices","cycle_rank_beta","edge_vertex_ratio",
 "row_degree_max","column_degree_max","row_degree_entropy_bits","column_degree_entropy_bits","coefficient_entropy_bits")
OUTCOMES=("classes_top1","classes_top5","classes_top10")

def entropy_hist(hist):
    total=sum(count for _,count in hist)
    if total<=0:return None
    return -sum((count/total)*math.log2(count/total) for _,count in hist if count>0)

def entropy_counts(values):
    total=sum(values)
    if total<=0:return None
    return -sum((v/total)*math.log2(v/total) for v in values if v>0)

def ranks(values):
    order=sorted(range(len(values)),key=lambda i:values[i]);out=[0.0]*len(values);i=0
    while i<len(order):
        j=i+1
        while j<len(order) and values[order[j]]==values[order[i]]:j+=1
        rank=((i+1)+j)/2.0
        for k in range(i,j):out[order[k]]=rank
        i=j
    return out

def spearman(x,y):
    if len(x)!=len(y) or len(x)<2:return None
    rx,ry=ranks(x),ranks(y);mx=sum(rx)/len(rx);my=sum(ry)/len(ry)
    dx=[v-mx for v in rx];dy=[v-my for v in ry]
    den=math.sqrt(sum(v*v for v in dx)*sum(v*v for v in dy))
    return sum(a*b for a,b in zip(dx,dy))/den if den else None

def quantile(values,q):
    if not values:return None
    z=sorted(values);pos=(len(z)-1)*q;lo=math.floor(pos);hi=math.ceil(pos)
    return z[lo]+(z[hi]-z[lo])*(pos-lo)

def summary(values):
    if not values:return {"n":0,"minimum":None,"q25":None,"median":None,"q75":None,"maximum":None,"mean":None}
    return {"n":len(values),"minimum":min(values),"q25":quantile(values,.25),"median":quantile(values,.5),
      "q75":quantile(values,.75),"maximum":max(values),"mean":sum(values)/len(values)}

def structural_features(record,c8):
    root=record["root"];rows=int(record["rows"]);cols=int(record["columns"]);edges=int(record["edges"])
    rh=record["row_degree_histogram"];ch=record["column_degree_histogram"];fh=record["coefficient_histogram"]
    if not rows or not cols or edges<=0:raise ValueError(f"nontrivial component has invalid dimensions: {root}")
    if sum(int(n) for _,n in rh)!=rows or sum(int(d)*int(n) for d,n in rh)!=edges:raise ValueError(f"row degree histogram mismatch: {root}")
    if sum(int(n) for _,n in ch)!=cols or sum(int(d)*int(n) for d,n in ch)!=edges:raise ValueError(f"column degree histogram mismatch: {root}")
    if sum(map(int,fh))!=edges:raise ValueError(f"coefficient histogram mismatch: {root}")
    vertices=rows+cols;beta=edges-vertices+1
    if beta<0:raise ValueError(f"negative cycle rank: {root}")
    return {"component_root":root,"C8_total":int(c8),"rows":rows,"columns":cols,"edges":edges,
      "vertices":vertices,"cycle_rank_beta":beta,"edge_vertex_ratio":edges/vertices,
      "row_degree_max":max(int(d) for d,_ in rh),"column_degree_max":max(int(d) for d,_ in ch),
      "row_degree_entropy_bits":entropy_hist([(int(d),int(n)) for d,n in rh]),
      "column_degree_entropy_bits":entropy_hist([(int(d),int(n)) for d,n in ch]),
      "coefficient_entropy_bits":entropy_counts([int(x) for x in fh])}

def extract_recurrence(ah713,group,sign,direction):
    obj=ah713["groups"][group][sign][direction]
    n=obj["eligible_class_count"]
    counts={}
    for rec in obj["root_recurrence"]:
        root=int(rec["component_root"])
        counts[root]={k:int(rec[k]) for k in OUTCOMES}
    rebuilt={}
    for cls in obj["eligible_classes"]:
        roots=cls["top10_roots"]
        for rank,root in enumerate(roots,1):
            entry=rebuilt.setdefault(int(root),{k:0 for k in OUTCOMES})
            entry["classes_top1"]+=int(rank==1)
            entry["classes_top5"]+=int(rank<=5)
            entry["classes_top10"]+=1
    if rebuilt!=counts:raise ValueError(f"AH.7.13 recurrence table does not reproduce from class lists: {group}/{sign}/{direction}")
    if any(v[k]>n for v in counts.values() for k in OUTCOMES):raise ValueError("recurrence exceeds eligible class count")
    return n,counts

def analyze_slice(features,group,sign,direction,nclasses,counts):
    roots=sorted(features)
    rows=[]
    for root in roots:
        rec={"component_root":root,**features[root]}
        rec.update(counts.get(root,{k:0 for k in OUTCOMES}))
        rows.append(rec)
    subsets={"all_35294":rows,"positive_C8_only":[x for x in rows if x["C8_total"]>0]}
    corr={}
    for subset_name,subset in subsets.items():
        corr[subset_name]={}
        for outcome in OUTCOMES:
            corr[subset_name][outcome]={feat:spearman([x[outcome] for x in subset],[x[feat] for x in subset])
              for feat in FEATURES}
    contrast={}
    for subset_name,subset in subsets.items():
        selected=[x for x in subset if x["classes_top10"]>0]
        unselected=[x for x in subset if x["classes_top10"]==0]
        contrast[subset_name]={feat:{"appeared_top10":summary([x[feat] for x in selected]),
                    "never_top10":summary([x[feat] for x in unselected])} for feat in FEATURES}
    top=sorted(rows,key=lambda x:(-x["classes_top1"],-x["classes_top5"],-x["classes_top10"],x["component_root"]))
    top=[x for x in top if x["classes_top10"]>0][:25]
    return {"eligible_D8_class_count":nclasses,"component_universe_count":len(rows),
      "positive_C8_component_count":len(subsets["positive_C8_only"]),
      "components_appearing_top10_at_least_once":len(selected),
      "feature_spearman":corr,"top10_appeared_vs_never_summary":contrast,
      "most_recurrent_components_top25":top}

def analyze(ah71,ab,ah713):
    if ah71.get("status") not in ("passed","homologated"):raise ValueError("AH.7.1 census not validated")
    if ab.get("status")!="passed" or ab.get("components")!=40709:raise ValueError("583-AB structural census not validated")
    if ah713.get("status")!="validated":raise ValueError("AH.7.13 recurrence input not validated")
    components=ah71.get("joint_by_component_decompositions")
    if not isinstance(components,list) or len(components)!=35294:raise ValueError("AH.7.1 component universe mismatch")
    c8_by_root={}
    for item in components:
        root=item.get("component_root");c8=item.get("C8_total")
        if type(root) is not int or root in c8_by_root or type(c8) is not int or c8<0:raise ValueError("invalid/duplicate AH.7.1 root")
        c8_by_root[root]=c8
    structural=ab.get("components_data")
    if not isinstance(structural,list) or len(structural)!=40709:raise ValueError("583-AB structural universe mismatch")
    ab_by_root={}
    for item in structural:
        root=item.get("root")
        if type(root) is not int or root in ab_by_root:raise ValueError("invalid/duplicate 583-AB root")
        ab_by_root[root]=item
    roots_a=set(c8_by_root);roots_b=set(ab_by_root)
    if not roots_a.issubset(roots_b):raise ValueError(f"AH.7.1 roots absent from 583-AB: {len(roots_a-roots_b)}")
    if len(roots_b-roots_a)!=5415:raise ValueError("unexpected 583-AB-only component count")
    features={root:structural_features(ab_by_root[root],c8) for root,c8 in c8_by_root.items()}
    if sum(x["C8_total"]>0 for x in features.values())!=20909:raise ValueError("positive C8 component count mismatch")
    if sum(x["C8_total"]==0 for x in features.values())!=14385:raise ValueError("zero C8 component count mismatch")
    results={}
    for group in GROUPS:
        results[group]={}
        for sign in SIGNS:
            results[group][sign]={}
            for direction in DIRECTIONS:
                n,counts=extract_recurrence(ah713,group,sign,direction)
                results[group][sign][direction]=analyze_slice(features,group,sign,direction,n,counts)
    # Explicitly record structural profiles for the roots most often dominant in the primary global-positive analyses.
    primary={}
    for direction in DIRECTIONS:
        obj=results["global"]["positive"][direction]
        primary[direction]=obj["most_recurrent_components_top25"][:15]
    return {"status":"validated","sources":{
      "AH.7.1":"run 49803451685 / artifact 17008002286 / JSON SHA-256 "+EXPECTED_SHA["ah71"],
      "583-AB":"run 49766437176 / artifact 16981704053 / JSON SHA-256 "+EXPECTED_SHA["ab"],
      "AH.7.13":"run 49908566904 / artifact 17050436602 / JSON SHA-256 "+EXPECTED_SHA["ah713"]},
      "crosswalk":{"AH.7.1_components":len(roots_a),"583_AB_components":len(roots_b),
        "matched_roots":len(roots_a&roots_b),"AH7_1_roots_missing_from_AB":len(roots_a-roots_b),
        "AB_components_without_AH7_1_paths":len(roots_b-roots_a),
        "positive_C8_components":20909,"zero_C8_components":14385},
      "feature_definitions":"beta=e-(rows+columns)+1; edge_vertex_ratio=e/(rows+columns); degree and coefficient entropies use exact integer histograms with Shannon base-2 entropy.",
      "primary_global_positive_recurrence":primary,"groups":results,
      "interpretation_limit":"Descriptive finite-census rank associations with top-10-truncated recurrence counts; no p-values, IID inference, causality, independent replication, or topological invariance. DSU roots are operational keys, not canonical identifiers."}

def load_json(path,expected):
    raw=path.read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    if digest!=expected:raise ValueError(f"SHA-256 mismatch for {path}: {digest}")
    return json.loads(raw)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--ah71",type=Path,required=True);p.add_argument("--ab",type=Path,required=True)
    p.add_argument("--ah713",type=Path,required=True);p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    data=analyze(load_json(a.ah71,EXPECTED_SHA["ah71"]),load_json(a.ab,EXPECTED_SHA["ab"]),load_json(a.ah713,EXPECTED_SHA["ah713"]))
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":data["status"],"crosswalk":data["crosswalk"]},sort_keys=True))
if __name__=="__main__":main()
