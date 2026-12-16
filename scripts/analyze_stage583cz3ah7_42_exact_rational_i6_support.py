#!/usr/bin/env python3
"""AH.7.42: exact rational certificates for sixth finite differences on the 6x15 grid."""
from __future__ import annotations
import argparse,hashlib,importlib.util,itertools,json,sys
from fractions import Fraction
from pathlib import Path
import mpmath as mp

sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah736",HERE/"analyze_stage583cz3ah7_36_extreme_sixth_order_provenance.py")
ah736=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah736)
base=ah736.base
HASH37="64ad586ed138dfd49c31ecb2ed5323837f3f5a8fcb0c600fb2194e21e868663b"
ZERO=mp.mpf("1e-70")
CENTER=("P04","P05","P11","P18","P20","P24")
TARGET_CLASS="P13";TARGET_WORD="11111111"

def load_checked(path):
 raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
 if digest!=HASH37:raise ValueError(f"AH.7.37 SHA-256 mismatch: {digest}")
 d=json.loads(raw)
 if d.get("status")!="validated" or d.get("stage")!="AH.7.37":raise ValueError("AH.7.37 artifact invalid")
 return d

def subsets(Q):
 return [tuple(x) for k in range(7) for x in itertools.combinations(Q,k)]

def alternating_product(ratios):
 product=Fraction(1,1)
 for excluded,ratio in ratios:
  sign=(-1)**(6-len(excluded))
  product=product*ratio if sign==1 else product/ratio
 return product

def exact_state_counts(positive,word_index,hi,excluded,target_class=TARGET_CLASS):
 excluded=set(excluded)
 selected=[c for c in positive if c["profile_id"] not in excluded]
 N=sum(int(c["multiplicity"])*sum(int(row[hi]) for row in c["matrix"]) for c in selected)
 nw=sum(int(c["multiplicity"])*int(c["matrix"][word_index][hi]) for c in selected)
 target=next(c for c in positive if c["profile_id"]==target_class)
 cm=sum(int(row[hi]) for row in target["matrix"])
 n=int(target["matrix"][word_index][hi])
 if min(n,N,nw,cm)<=0:raise ValueError(f"undefined R for excluded={sorted(excluded)}")
 return n,N,nw,cm

def ratio_from_counts(counts):
 n,N,nw,cm=counts
 return Fraction(n*N,nw*cm)

def fraction_certificate(product,precision):
 num=str(product.numerator);den=str(product.denominator)
 if product==1 and (num,den)!=("1","1"):raise ValueError("unit rational did not reduce to 1/1")
 with mp.workdps(precision):
  log=mp.mpf(0) if product==1 else mp.log(mp.mpf(product.numerator)/mp.mpf(product.denominator))/mp.log(2)
 return {"product_is_one":product==1,"numerator_digits":len(num),"denominator_digits":len(den),
  "numerator_sha256":hashlib.sha256(num.encode()).hexdigest(),
  "denominator_sha256":hashlib.sha256(den.encode()).hexdigest(),
  "numerator":num if product==1 else None,"denominator":den if product==1 else None,
  "log2_product_bits":mp.nstr(log,precision)}

def analyze(inputs,ah37,precision=80):
 if precision<50:raise ValueError("precision must be at least 50 digits")
 classes=base.ah727.ah718.prepare_classes(inputs[0],inputs[1],inputs[2],inputs[3])
 words=inputs[4].get("D8_class_order")
 if inputs[4].get("status")!="validated" or not isinstance(words,list) or len(words)!=30 or TARGET_WORD not in words:
  raise ValueError("AH.7.20 D8 word order invalid")
 positive=sorted((c for c in classes if sum(map(sum,c["matrix"]))>0),key=lambda c:c["profile_id"])
 if len(positive)!=22 or sum(int(c["multiplicity"]) for c in positive)!=20909:raise ValueError("positive class partition mismatch")
 wi=words.index(TARGET_WORD)
 results={}
 for hi,h in enumerate(base.HOLONOMIES):
  rows=ah37["results_by_holonomy"][h]["neighbor_rows_ranked_by_fixed_witness_abs"]
  if len(rows)!=90:raise ValueError("AH.7.37 grid must have 90 cells")
  qlist=[tuple(x["excluded_classes"]) for x in rows]
  needed={tuple(sorted(E)) for Q in qlist for E in subsets(Q)}
  count_cache={E:exact_state_counts(positive,wi,hi,E) for E in sorted(needed,key=lambda z:(len(z),z))}
  certificates=[];unit_by_added={};unit_by_removed={}
  with mp.workdps(precision):
   for source in rows:
    Q=tuple(source["excluded_classes"])
    ratios=[(E,ratio_from_counts(count_cache[tuple(sorted(E))])) for E in subsets(Q)]
    product=alternating_product(ratios)
    cert=fraction_certificate(product,precision)
    source_i6=mp.mpf(source["fixed_witness_signed_I6_bits"])
    exact_i6=mp.mpf(cert["log2_product_bits"])
    error=abs(exact_i6-source_i6)
    if error>mp.mpf("1e-70"):raise ValueError(f"exact rational/log reconciliation failed {h}/{Q}: {error}")
    row={"removed_class":source["removed_from_center"],"added_class":source["added_class"],
     "excluded_classes":list(Q),**cert,"source_AH37_I6_bits":source["fixed_witness_signed_I6_bits"],
     "absolute_reconciliation_error_bits":mp.nstr(error,precision)}
    certificates.append(row)
    if product==1:
     unit_by_added[row["added_class"]]=unit_by_added.get(row["added_class"],0)+1
     unit_by_removed[row["removed_class"]]=unit_by_removed.get(row["removed_class"],0)+1
  unit=[x for x in certificates if x["product_is_one"]]
  nonunit=[x for x in certificates if not x["product_is_one"]]
  results[h]={"cell_count":len(certificates),"exact_unit_product_count":len(unit),
   "nonunit_product_count":len(nonunit),"unit_products_by_added_class":unit_by_added,
   "unit_products_by_removed_class":unit_by_removed,
   "unit_product_cells":[{"removed_class":x["removed_class"],"added_class":x["added_class"],
     "numerator":x["numerator"],"denominator":x["denominator"]} for x in unit],
   "nonunit_product_certificate_summaries":[{k:x[k] for k in ("removed_class","added_class","numerator_digits",
     "denominator_digits","numerator_sha256","denominator_sha256","log2_product_bits")} for x in nonunit],
   "all_90_cell_certificates":certificates,
   "reconciliation_max_error_bits":mp.nstr(max(mp.mpf(x["absolute_reconciliation_error_bits"]) for x in certificates),precision),
   "distinct_inserted_classes_with_unit_product":sorted(unit_by_added)}
 return {"status":"validated","stage":"AH.7.42","precision_decimal_digits":precision,
  "method":"For every one-swap cell, recompute integer marginals for all 64 subsets, form the exact reduced Fraction product Π6=∏R(E)^((-1)^(6-|E|)), and compare log2(Π6) with AH.7.37 at 80 digits. Unit products are certified exactly as 1/1; nonunit products carry reduced numerator/denominator digit lengths and SHA-256.",
  "source_sha256":{"ah37":HASH37},
  "target":{"retained_class":TARGET_CLASS,"word":TARGET_WORD},
  "design":{"cells_per_holonomy":90,"holonomies":list(base.HOLONOMIES),"rational_terms_per_cell":64},
  "interpretation_limit":"Exact rational identity for this finite labelled functional; not an isotopy invariant, causal explanation, or universal theorem.",
  "results_by_holonomy":results}

def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah720"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--ah37",type=Path,required=True);p.add_argument("--output",type=Path,required=True)
 p.add_argument("--precision",type=int,default=80);v=p.parse_args()
 ah37=load_checked(v.ah37)
 src=[base.load_json(getattr(v,n),n) for n in ("ah71","ab","ah716","ah717","ah720")]
 d=analyze(src,ah37,v.precision);v.output.parent.mkdir(parents=True,exist_ok=True)
 v.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"exact_unit_products":{h:d["results_by_holonomy"][h]["exact_unit_product_count"] for h in base.HOLONOMIES},
  "nonunit_products":{h:d["results_by_holonomy"][h]["nonunit_product_count"] for h in base.HOLONOMIES}},sort_keys=True))
if __name__=="__main__":main()
