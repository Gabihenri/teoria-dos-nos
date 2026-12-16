#!/usr/bin/env python3
"""AH.7.39: class-mass normalization of local sixth-order influence."""
from __future__ import annotations
import argparse,hashlib,importlib.util,json
from pathlib import Path
import mpmath as mp

HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah738",HERE/"analyze_stage583cz3ah7_38_structural_profiles_vs_local_landscape.py")
ah738=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah738)
EXPECTED_AH37="64ad586ed138dfd49c31ecb2ed5323837f3f5a8fcb0c600fb2194e21e868663b"
EXPECTED_AH38="d7198b7a45a6b33a2494b8b84681dd11883be9b293d50ae88e770c0f4c348124"
ZERO_TOL=mp.mpf("1e-70")

def load_checked(path,expected,stage):
 raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
 if digest!=expected:raise ValueError(f"{stage} SHA-256 mismatch: {digest}")
 d=json.loads(raw)
 if d.get("status")!="validated" or d.get("stage")!=stage:raise ValueError(f"{stage} artifact invalid")
 return d

def class_mass(multiplicity,c8_per_component):
 m=int(multiplicity);c=int(c8_per_component)
 if m<=0 or c<0:raise ValueError("invalid class multiplicity or C8 count")
 return m*c

def safe_ratio(numerator,denominator,precision=80):
 with mp.workdps(precision):
  d=mp.mpf(str(denominator))
  return None if d==0 else mp.nstr(mp.mpf(str(numerator))/d,precision)

def analyze(ah37,ah38,precision=80):
 if precision<50:raise ValueError("precision must be at least 50 digits")
 results={}
 for h,v in ah38["results_by_holonomy"].items():
  if h not in ("{1,4}","{2,3}"):raise ValueError("unexpected holonomy")
  source_added=ah37["results_by_holonomy"][h]["grouped_by_added_class"]
  if set(source_added)!={x["profile_id"] for x in v["inserted_class_profiles"]}:
   raise ValueError("AH.7.37/AH.7.38 inserted class mismatch")
  for item in v["inserted_class_profiles"]:
   src=source_added[item["profile_id"]]
   if abs(mp.mpf(item["mean_abs_I6_bits"])-mp.mpf(src["mean_abs_I6_bits"]))>mp.mpf("1e-70"):
    raise ValueError("AH.7.37/AH.7.38 mean effect reconciliation failed")
  rows=[]
  for item in v["inserted_class_profiles"]:
   f=item["features"];mult=int(f["multiplicity"]);c8=int(f["C8_total_per_component"])
   class_c8=class_mass(mult,c8)
   mass14=mult*int(f["mass_h14"]);mass23=mult*int(f["mass_h23"])
   mean=mp.mpf(item["mean_abs_I6_bits"]);maximum=mp.mpf(item["max_abs_I6_bits"])
   with mp.workdps(precision):
    rows.append({"profile_id":item["profile_id"],"multiplicity":mult,"C8_total_per_component":c8,
     "C8_total_class":class_c8,"class_mass_h14":mass14,"class_mass_h23":mass23,
     "mean_abs_I6_bits":mp.nstr(mean,precision),"max_abs_I6_bits":mp.nstr(maximum,precision),
     "mean_effect_per_component_C8":safe_ratio(mean,c8,precision),
     "mean_effect_per_class_C8":safe_ratio(mean,class_c8,precision),
     "mean_effect_per_class_mass_h14":safe_ratio(mean,mass14,precision),
     "mean_effect_per_class_mass_h23":safe_ratio(mean,mass23,precision),
     "numerically_zero_at_1e-70":abs(mean)<ZERO_TOL})
  if len(rows)!=15:raise ValueError("expected exactly 15 inserted classes")
  groups={}
  for mult in sorted({x["multiplicity"] for x in rows}):
   z=[x for x in rows if x["multiplicity"]==mult]
   vals=sorted(mp.mpf(x["mean_abs_I6_bits"]) for x in z)
   with mp.workdps(precision):
    groups[str(mult)]={"class_count":len(z),"profile_ids":[x["profile_id"] for x in z],
     "mean_raw_effect_bits":mp.nstr(sum(vals)/len(vals),precision),
     "median_raw_effect_bits":mp.nstr(vals[len(vals)//2] if len(vals)%2 else (vals[len(vals)//2-1]+vals[len(vals)//2])/2,precision),
     "max_raw_effect_bits":mp.nstr(max(vals),precision),
     "total_C8_mass_sum":sum(x["C8_total_class"] for x in z)}
  same35=[x for x in rows if x["multiplicity"]==35]
  if len(same35)!=5 or {x["profile_id"] for x in same35}!={"P01","P09","P10","P17","P25"}:
   raise ValueError("multiplicity-35 stratum identity mismatch")
  x=[float(z["C8_total_per_component"]) for z in same35]
  y=[float(z["mean_abs_I6_bits"]) for z in same35]
  within35={"profile_ids":[z["profile_id"] for z in same35],
   "pearson_C8_per_component_vs_mean_effect":ah738.pearson(x,y),
   "spearman_C8_per_component_vs_mean_effect":ah738.pearson(ah738.ranks(x),ah738.ranks(y))}
  orderings={}
  for metric in ("mean_abs_I6_bits","mean_effect_per_component_C8","mean_effect_per_class_C8",
   "mean_effect_per_class_mass_h14","mean_effect_per_class_mass_h23"):
   valid=[z for z in rows if z[metric] is not None]
   orderings[metric]=[{"profile_id":z["profile_id"],"value":z[metric]} for z in sorted(valid,key=lambda z:mp.mpf(z[metric]),reverse=True)]
  correlations={}
  for feature in ("C8_total_per_component","C8_total_class","class_mass_h14","class_mass_h23","multiplicity"):
   xx=[float(z[feature]) for z in rows];yy=[float(z["mean_abs_I6_bits"]) for z in rows]
   correlations[feature]={"pearson_r":ah738.pearson(xx,yy),"spearman_rho":ah738.pearson(ah738.ranks(xx),ah738.ranks(yy))}
  results[h]={"class_count":len(rows),"multiplicity_strata":groups,"within_multiplicity_35":within35,
   "descriptive_correlations_raw_effect":correlations,"class_rows":rows,"rankings":orderings,
   "P25_P17_comparison":{pid:next(x for x in rows if x["profile_id"]==pid) for pid in ("P25","P17")}}
 return {"status":"validated","stage":"AH.7.39","precision_decimal_digits":precision,
  "method":"Recompute integer class masses as multiplicity times per-component C8 and holonomy masses. Normalize AH.7.37 mean/max absolute I6 by per-component C8, total class C8, and total class mass per holonomy. Stratify by multiplicity; within-stratum correlations are descriptive only.",
  "sources":{"ah37_sha256":EXPECTED_AH37,"ah38_sha256":EXPECTED_AH38},
  "zero_effect_tolerance_bits":"1e-70",
  "interpretation_limit":"Finite descriptive scaling analysis; normalized ratios are not causal effects, inferential estimates, or topological invariants.",
  "results_by_holonomy":results}

def main():
 p=argparse.ArgumentParser();p.add_argument("--ah37",type=Path,required=True);p.add_argument("--ah38",type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);p.add_argument("--precision",type=int,default=80);v=p.parse_args()
 d37=load_checked(v.ah37,EXPECTED_AH37,"AH.7.37");d38=load_checked(v.ah38,EXPECTED_AH38,"AH.7.38")
 d=analyze(d37,d38,v.precision);v.output.parent.mkdir(parents=True,exist_ok=True)
 v.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"multiplicity_strata":{h:d["results_by_holonomy"][h]["multiplicity_strata"] for h in d["results_by_holonomy"]}},sort_keys=True))
if __name__=="__main__":main()
