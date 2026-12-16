#!/usr/bin/env python3
"""AH.7.38: relate exact class descriptors to the AH.7.37 one-swap landscape."""
from __future__ import annotations
import argparse,hashlib,importlib.util,json,math
from pathlib import Path

HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah736",HERE/"analyze_stage583cz3ah7_36_extreme_sixth_order_provenance.py")
ah736=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah736)
base=ah736.base
EXPECTED_AH37="64ad586ed138dfd49c31ecb2ed5323837f3f5a8fcb0c600fb2194e21e868663b"
CENTER={"P04","P05","P11","P18","P20","P24"}
PROTECTED="P13"

def load_checked(path,expected,stage):
 raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
 if digest!=expected:raise ValueError(f"{stage} SHA-256 mismatch: {digest}")
 d=json.loads(raw)
 if d.get("status")!="validated" or d.get("stage")!=stage:raise ValueError(f"{stage} artifact invalid")
 return d,digest

def hist_features(hist):
 pairs=[(int(x[0]),int(x[1])) for x in hist]
 total=sum(n for _,n in pairs)
 mean=sum(deg*n for deg,n in pairs)/total if total else 0.0
 variance=sum(n*(deg-mean)**2 for deg,n in pairs)/total if total else 0.0
 return {"mean":mean,"max":max((deg for deg,n in pairs if n),default=0),"variance":variance}

def entropy_from_mass(values):
 total=sum(values)
 if total<=0:return 0.0
 return -sum((x/total)*math.log2(x/total) for x in values if x>0)

def class_features(classes,ab,ah716,words):
 h718=base.ah727.ah718
 profile_by_digest={}
 for p in ah716.get("repeated_profile_to_CU_cohort",[])+ah716.get("singleton_profile_classes",[]):
  dig=p["signature_sha256"];pid=p["profile_id"]
  if dig in profile_by_digest:raise ValueError("duplicate signature digest in AH.7.16")
  profile_by_digest[dig]=pid
 signatures={}
 for item in ab.get("components_data",[]):
  dig=h718.signature_hash(h718.signature(item))
  if dig in profile_by_digest:
   pid=profile_by_digest[dig];sig=h718.signature(item)
   if pid in signatures and signatures[pid]!=sig:raise ValueError("signature varies inside exact profile")
   signatures[pid]=sig
 positive=sorted((c for c in classes if sum(map(sum,c["matrix"]))>0),key=lambda x:x["profile_id"])
 if len(positive)!=22 or not {c["profile_id"] for c in positive}<=set(signatures):raise ValueError("positive class/signature map incomplete")
 wi=words.index("11111111")
 out={}
 for c in positive:
  pid=c["profile_id"];sig=signatures[pid];mat=c["matrix"]
  mass=[sum(row[h] for row in mat) for h in range(2)]
  target=[mat[wi][h] for h in range(2)]
  rh=hist_features(sig["row_degree_histogram"]);ch=hist_features(sig["column_degree_histogram"])
  coeff=[int(x) for x in sig["coefficient_histogram"]]
  out[pid]={"profile_id":pid,"exact_class_label":c["exact_class_label"],"class_type":c["class_type"],
   "multiplicity":int(c["multiplicity"]),"C8_total_per_component":int(c["C8_total"]),
   "local_MI_bits":float(c["local_MI_bits"]),
   "matrix_support_cells":sum(v>0 for row in mat for v in row),
   "mass_h14":mass[0],"mass_h23":mass[1],
   "target_11111111_share_h14":target[0]/mass[0] if mass[0] else 0.0,
   "target_11111111_share_h23":target[1]/mass[1] if mass[1] else 0.0,
   "D8_word_entropy_h14_bits":entropy_from_mass([row[0] for row in mat]),
   "D8_word_entropy_h23_bits":entropy_from_mass([row[1] for row in mat]),
   "signature":{"rows":sig["rows"],"columns":sig["columns"],"edges":sig["edges"],
    "row_degree_histogram":sig["row_degree_histogram"],"column_degree_histogram":sig["column_degree_histogram"],
    "coefficient_histogram":coeff},
   "numeric_features":{"multiplicity":float(c["multiplicity"]),"C8_total_per_component":float(c["C8_total"]),
    "local_MI_bits":float(c["local_MI_bits"]),"matrix_support_cells":float(sum(v>0 for row in mat for v in row)),
    "mass_h14":float(mass[0]),"mass_h23":float(mass[1]),
    "target_11111111_share_h14":float(target[0]/mass[0] if mass[0] else 0.0),
    "target_11111111_share_h23":float(target[1]/mass[1] if mass[1] else 0.0),
    "D8_word_entropy_h14_bits":float(entropy_from_mass([row[0] for row in mat])),
    "D8_word_entropy_h23_bits":float(entropy_from_mass([row[1] for row in mat])),
    "signature_rows":float(sig["rows"]),"signature_columns":float(sig["columns"]),
    "signature_edges":float(sig["edges"]),"row_degree_mean":rh["mean"],"row_degree_max":float(rh["max"]),
    "row_degree_variance":rh["variance"],"column_degree_mean":ch["mean"],"column_degree_max":float(ch["max"]),
    "column_degree_variance":ch["variance"],"coefficient_nonzero_bins":float(sum(x>0 for x in coeff)),
    "coefficient_total":float(sum(coeff)),"coefficient_max_bin_count":float(max(coeff,default=0))}}
 return out

def ranks(values):
 order=sorted(range(len(values)),key=lambda i:values[i]);result=[0.0]*len(values);i=0
 while i<len(order):
  j=i+1
  while j<len(order) and values[order[j]]==values[order[i]]:j+=1
  avg=((i+1)+j)/2
  for k in range(i,j):result[order[k]]=avg
  i=j
 return result

def pearson(x,y):
 n=len(x)
 if n<2:return None
 mx=sum(x)/n;my=sum(y)/n
 vx=sum((a-mx)**2 for a in x);vy=sum((b-my)**2 for b in y)
 if vx==0 or vy==0:return None
 return sum((a-mx)*(b-my) for a,b in zip(x,y))/math.sqrt(vx*vy)

def correlations(records,features,target):
 out={}
 for feature in features:
  x=[r["features"]["numeric_features"][feature] for r in records]
  out[feature]={"pearson_r":pearson(x,target),"spearman_rho":pearson(ranks(x),ranks(target))}
 return out

def analyze(ah71,ab,ah716,ah717,ah720,ah37):
 if ah720.get("status")!="validated":raise ValueError("AH.7.20 invalid")
 classes=base.ah727.ah718.prepare_classes(ah71,ab,ah716,ah717)
 words=ah720["D8_class_order"]
 features=class_features(classes,ab,ah716,words)
 results={}
 for h in base.HOLONOMIES:
  z=ah37["results_by_holonomy"][h]
  added=z["grouped_by_added_class"];removed=z["grouped_by_removed_class"]
  if set(added)!=(set(features)-CENTER-{PROTECTED}):raise ValueError("AH.7.37 inserted-class set does not match 15 eligible profiles")
  if set(removed)!=CENTER:raise ValueError("AH.7.37 removed-class set does not match center sextuple")
  added_rows=[]
  for pid,eff in sorted(added.items()):
   added_rows.append({"profile_id":pid,"features":features[pid],
    "mean_abs_I6_bits":eff["mean_abs_I6_bits"],"max_abs_I6_bits":eff["max_abs_I6_bits"],
    "neighbor_count":eff["neighbor_count"]})
  removed_rows=[]
  for pid,eff in sorted(removed.items()):
   removed_rows.append({"profile_id":pid,"features":features[pid],
    "mean_abs_I6_bits":eff["mean_abs_I6_bits"],"max_abs_I6_bits":eff["max_abs_I6_bits"],
    "neighbor_count":eff["neighbor_count"]})
  numeric_features=sorted(next(iter(features.values()))["numeric_features"])
  mean_targets=[float(x["mean_abs_I6_bits"]) for x in added_rows]
  max_targets=[float(x["max_abs_I6_bits"]) for x in added_rows]
  results[h]={"inserted_class_count":len(added_rows),"removed_class_count":len(removed_rows),
   "inserted_class_profiles":added_rows,"removed_class_profiles":removed_rows,
   "descriptive_correlations_mean_abs_I6":correlations(added_rows,numeric_features,mean_targets),
   "descriptive_correlations_max_abs_I6":correlations(added_rows,numeric_features,max_targets),
   "highest_mean_effect_insertions":sorted(added_rows,key=lambda x:(-float(x["mean_abs_I6_bits"]),x["profile_id"]))[:5],
   "lowest_mean_effect_insertions":sorted(added_rows,key=lambda x:(float(x["mean_abs_I6_bits"]),x["profile_id"]))[:5],
   "structural_focus":{"P25":features["P25"],"P17":features["P17"],
    "P04":features["P04"],"P20":features["P20"],"P24":features["P24"],
    "P05":features["P05"],"P11":features["P11"],"P18":features["P18"]}}
 return {"status":"validated","stage":"AH.7.38",
  "method":"Map exact 583-AB signatures to AH.7.16 profile IDs, combine with AH.7.18 prepared C8 matrices and AH.7.37 one-swap effects. Compute Pearson/Spearman associations descriptively over 15 eligible inserted classes; no p-values or inferential claims.",
  "class_count_positive":len(features),"inserted_class_count":15,"removed_class_count":6,
  "sources":{"ah37_sha256":EXPECTED_AH37},
  "interpretation_limit":"Descriptive finite-class association only; no causal, inferential, isotopy-invariance, or universality conclusion.",
  "results_by_holonomy":results}

def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah720"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--ah37",type=Path,required=True);p.add_argument("--output",type=Path,required=True);v=p.parse_args()
 ah37,_=load_checked(v.ah37,EXPECTED_AH37,"AH.7.37")
 src=[base.load_json(getattr(v,n),n) for n in ("ah71","ab","ah716","ah717","ah720")]
 d=analyze(*src,ah37);v.output.parent.mkdir(parents=True,exist_ok=True)
 v.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"inserted_classes":15,"removed_classes":6},sort_keys=True))
if __name__=="__main__":main()
