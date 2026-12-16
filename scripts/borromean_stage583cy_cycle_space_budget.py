#!/usr/bin/env python3
"""Etapa 583-CY: exact cycle-space dimension budget by class and multiplicity."""
import argparse
import hashlib
import json
from pathlib import Path

EXPECTED_CX_ZIP_SHA256 = "d8f286b7cbb420f600bad07ffbab7c87475751c9ce6a9ea0b30e3729a56094b4"

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--artifact-json",type=Path,required=True)
    p.add_argument("--source-artifact-zip-sha256",required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    a=p.parse_args()
    raw=a.artifact_json.read_bytes()
    json_sha=hashlib.sha256(raw).hexdigest()
    if a.source_artifact_zip_sha256!=EXPECTED_CX_ZIP_SHA256:
        raise ValueError("unexpected 583-CX artifact digest")
    cx=json.loads(raw)
    if cx["exact_class_count"]!=26 or cx["nontrivial_component_count"]!=40709:
        raise ValueError("unexpected upstream component/class counts")
    profiles=cx["class_profiles"]
    if len(profiles)!=26: raise ValueError("expected 26 class profiles")
    total_beta=0
    total_edges=0
    total_vertices=0
    total_components=0
    by_mult={}
    classes=[]
    for x in profiles:
        r=x["row_vertices"]; c=x["column_vertices"]; e=x["edges"]; m=x["multiplicity"]
        beta=e-(r+c)+1
        if beta!=x["cycle_rank_beta"]: raise ValueError("cycle rank mismatch")
        if beta<0: raise ValueError("negative cycle rank")
        total_beta+=beta*m
        total_edges+=e*m
        total_vertices+=(r+c)*m
        total_components+=m
        b=by_mult.setdefault(str(m),{"multiplicity_per_class":m,"class_count":0,"component_count":0,"cycle_space_dimension":0,"edges_weighted":0,"vertices_weighted":0})
        b["class_count"]+=1; b["component_count"]+=m
        b["cycle_space_dimension"]+=beta*m
        b["edges_weighted"]+=e*m; b["vertices_weighted"]+=(r+c)*m
        classes.append({"representative_component_id":x["representative_component_id"],"multiplicity":m,"vertices":r+c,"edges":e,"beta_per_component":beta,"weighted_cycle_dimension":beta*m})
    identity=total_edges-total_vertices+total_components
    if (total_edges,total_vertices,total_components,total_beta)!=(2984225,1814100,40709,1210834):
        raise ValueError("global weighted totals/cycle-space dimension mismatch")
    if identity!=total_beta: raise ValueError("E - V + C identity failed")
    if sum(x["cycle_space_dimension"] for x in by_mult.values())!=total_beta:
        raise ValueError("multiplicity-family cycle budget does not sum")
    giant=sum(x["weighted_cycle_dimension"] for x in classes if x["multiplicity"]==1)
    result={
      "stage":"583-CY-cycle-space-dimension-budget",
      "status":"passed",
      "source_stage":"583-CX",
      "source_artifact_zip_sha256":a.source_artifact_zip_sha256,
      "source_artifact_json_sha256":json_sha,
      "source_input_sha256":cx["source_input_sha256"],
      "equations_compressed_sha256":cx["equations_compressed_sha256"],
      "field":"F5",
      "exact_class_count":26,
      "nontrivial_component_count":total_components,
      "weighted_graph_totals":{"vertices":total_vertices,"edges":total_edges,"components":total_components},
      "cycle_space_dimension_total":total_beta,
      "euler_identity":{"edges_minus_vertices_plus_components":identity,"verified":True},
      "cycle_dimension_by_multiplicity":sorted(by_mult.values(),key=lambda x:x["multiplicity_per_class"]),
      "four_multiplicity_one_components":{"cycle_space_dimension":giant,"share_of_total":giant/total_beta},
      "class_cycle_dimensions":classes,
      "scope_limit":"Dimension of the graph cycle space for the certified bipartite incidence components; not the nullity of the original coefficient matrix and not a nonlinear or geometric invariant."
    }
    a.output_dir.mkdir(parents=True,exist_ok=True)
    (a.output_dir/"borromean_stage583cy_cycle_space_budget_f5.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="class_cycle_dimensions"},sort_keys=True))
if __name__=="__main__": main()
