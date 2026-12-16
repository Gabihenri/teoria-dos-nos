#!/usr/bin/env python3
"""AH.7.46: exact minimum hitting sets for significant sextuple families."""
from __future__ import annotations
import argparse,hashlib,itertools,json
from pathlib import Path

MANIFEST_SHA="c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595"
SOURCE_SHA="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"
ACTIVE=("P01","P04","P05","P09","P10","P11","P13","P17","P18","P20","P23","P24","P25")

def load_manifest(path):
 raw=path.read_bytes()
 if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA:raise ValueError("manifest checksum mismatch")
 d=json.loads(raw)
 if d.get("source_sha256")!=SOURCE_SHA or d.get("active_classes")!=list(ACTIVE):raise ValueError("manifest provenance or active partition mismatch")
 return d

def minimum_transversals(sextuples,universe=ACTIVE):
 sets=[frozenset(x) for x in sextuples]
 if not sets:raise ValueError("empty sextuple family")
 if any(not s or not s<=set(universe) for s in sets):raise ValueError("invalid sextuple")
 intersection=set(sets[0])
 for s in sets[1:]:intersection.intersection_update(s)
 for k in range(1,len(universe)+1):
  sols=[list(c) for c in itertools.combinations(universe,k) if all(set(c)&s for s in sets)]
  if sols:return {"minimum_cardinality":k,"solution_count":len(sols),"solutions":sols,"global_intersection":sorted(intersection)}
 raise AssertionError("universe itself must hit every nonempty sextuple")

def analyze(manifest):
 families={}
 for t in ("0.01","0.1"):
  sets={}
  for h in ("{1,4}","{2,3}"):
   q=manifest["thresholds"][h][t]
   expected={"{1,4}":{"0.01":48,"0.1":8},"{2,3}":{"0.01":45,"0.1":2}}[h][t]
   if len(q)!=expected:raise ValueError("significant family size mismatch")
   sets[h]=q
  union=sorted({tuple(q) for h in sets for q in sets[h]})
  families[t]={h:minimum_transversals(q) for h,q in sets.items()}
  families[t]["union"] = minimum_transversals(union)
 return {"status":"validated","stage":"AH.7.46","source_sha256":SOURCE_SHA,"manifest_sha256":MANIFEST_SHA,
  "active_classes":list(ACTIVE),"results_by_threshold":families,
  "interpretation_limit":"Exact minimum transversals for finite threshold-selected labelled families only; not causal sets or topological invariants."}

def main():
 p=argparse.ArgumentParser();p.add_argument("--manifest",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
 d=analyze(load_manifest(a.manifest));a.output.parent.mkdir(parents=True,exist_ok=True)
 a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({t:{h:{"k":x["minimum_cardinality"],"n":x["solution_count"],"intersection":x["global_intersection"]} for h,x in v.items()} for t,v in d["results_by_threshold"].items()},sort_keys=True))
if __name__=="__main__":main()
