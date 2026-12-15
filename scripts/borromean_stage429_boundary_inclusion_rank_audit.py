#!/usr/bin/env python3
"""Stage 429: audit ranks and kernel dimensions of the verified Stage 428 maps."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"certificados/borromean_stage428_induced_h1_maps_finite_fields.json"
OUT=ROOT/"certificados/borromean_stage429_boundary_inclusion_rank_audit.json"

def rank(columns,p):
    rows=len(columns[0])
    matrix=[[columns[j][i]%p for j in range(len(columns))] for i in range(rows)]
    r=0
    for c in range(len(columns)):
        pivot=next((i for i in range(r,rows) if matrix[i][c]%p),None)
        if pivot is None:continue
        matrix[r],matrix[pivot]=matrix[pivot],matrix[r]
        inv=pow(matrix[r][c],-1,p)
        matrix[r]=[(x*inv)%p for x in matrix[r]]
        for i in range(rows):
            if i==r:continue
            factor=matrix[i][c]
            if factor:
                matrix[i]=[(a-factor*b)%p for a,b in zip(matrix[i],matrix[r])]
        r+=1
        if r==rows:break
    return r

def main():
    cert=json.loads(SOURCE.read_text())
    assert cert["status"]=="verified"
    results=[]
    for p,field in cert["fields"].items():
        p=int(p)
        assert field["compact_core_H1_dimension"]==3
        for comp in field["components"]:
            cols=comp["columns"]
            assert len(cols)==2 and all(len(v)==3 for v in cols)
            r=rank(cols,p)
            k=2-r
            assert r==1 and k==1,(p,comp["component"],r,k)
            results.append({"field":p,"component":comp["component"],"matrix_columns":cols,"rank":r,"kernel_dimension":k,"image_dimension":r})
    payload={"stage":429,"status":"verified_finite_field_rank_audit","source":"certificados/borromean_stage428_induced_h1_maps_finite_fields.json","results":results,"conclusion":"Each boundary-component inclusion H1 map has rank 1 and one-dimensional kernel over each of F_2, F_3 and F_1000003.","limitations":["Kernel vectors are expressed in field-dependent algorithmic bases; no common integral peripheral cycle is identified.","Finite-field ranks do not establish the integral Smith normal form or exclude torsion at untested primes.","No meridian-longitude identification or geometric cusp-label matching is made."],"verifier":"scripts/borromean_stage429_boundary_inclusion_rank_audit.py"}
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    for x in results:print("F_%d component %d rank=%d kernel_dim=%d"%(x["field"],x["component"],x["rank"],x["kernel_dimension"]))
    print("Stage 429: PASS")

if __name__=="__main__":main()
