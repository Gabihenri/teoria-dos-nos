#!/usr/bin/env python3
"""Stage 508: orient the Stage 507 Massey boundary restriction ambiently."""
from pathlib import Path
import hashlib
import json

ROOT=Path(__file__).resolve().parents[1]
C507=ROOT/"certificados/borromean_stage507_triple_massey_boundary_evaluation.json"
C435=ROOT/"certificados/borromean_stage435_oriented_boundary_fundamental_cycles.json"
C437=ROOT/"certificados/borromean_stage437_ambient_induced_boundary_orientations.json"
OUT=ROOT/"certificados/borromean_stage508_oriented_massey_boundary_restriction.json"

def sha_int_list(values):
    return hashlib.sha256("\n".join(str(int(x)) for x in values).encode()).hexdigest()

def main():
    c507=json.loads(C507.read_text(encoding="utf-8"))
    c435=json.loads(C435.read_text(encoding="utf-8"))
    c437=json.loads(C437.read_text(encoding="utf-8"))
    assert c507["status"]=="integral_triple_massey_representative_verified"
    assert c435["status"]=="verified_orientations_of_all_three_boundary_tori"
    assert c437["status"]=="verified_ambient_induced_orientations_on_all_boundary_tori"
    stage435={int(x["boundary_component"]):x for x in c435["components"]}
    stage437={int(x["boundary_component"]):x for x in c437["components"]}
    stage507={int(x["boundary_component"]):x for x in c507["boundary_restriction"]["components"]}
    rows=[]
    for cid in (1,2,3):
        a,b,c=stage507[cid],stage435[cid],stage437[cid]
        terms435=[[int(f),int(s)] for f,s in b["fundamental_cycle_triangle_signs"]]
        terms437=[[int(f),int(s)] for f,s in c["induced_boundary_fundamental_cycle_terms"]]
        # Stage 507's compact committed certificate stores the canonical
        # coefficient-vector hash, while Stage 435 stores the signed terms.
        # Recompute the same hash from Stage 435's complete signed cycle.
        assert sha_int_list([s for _,s in terms435])==a["fundamental_cycle_sha256"],(cid,"Stage 507/435 cycle hash mismatch")
        ratio=int(c["stage435_to_ambient_boundary_orientation_ratio"])
        assert terms437==[[f,ratio*s] for f,s in terms435],(cid,"ambient cycle mismatch")
        raw=int(a["massey_evaluation"])
        ambient=raw*ratio
        rows.append({
            "boundary_component":cid,
            "matched_meridian":a["matched_meridian_line"],
            "stage507_evaluation_internal_orientation":raw,
            "stage435_to_ambient_orientation_ratio":ratio,
            "ambient_induced_evaluation":ambient,
            "stage507_stage435_cycles_identical":True,
            "ambient_cycle_sha256":sha_int_list([s for _,s in terms437])
        })
    boundary_order=[x["ambient_induced_evaluation"] for x in rows]
    meridian_order=[boundary_order[1],boundary_order[0],boundary_order[2]]
    assert boundary_order==[0,1,-1],boundary_order
    assert meridian_order==[1,0,-1],meridian_order
    payload={
      "stage":508,"status":"verified_fully_oriented_massey_boundary_restriction",
      "source_stages":{"507":c507.get("ci_run"),"435":c435.get("workflow_run"),"437":c437.get("workflow_run")},
      "ambient_orientation_convention":"Orient tetrahedron 0 with sign +1 and propagate across paired faces; orient each boundary by outward-normal-first.",
      "massey_convention":c507["convention"],
      "boundary_order":["boundary 1 (m2)","boundary 2 (m1)","boundary 3 (m3)"],
      "internal_stage507_evaluation_vector":[int(x["massey_evaluation"]) for x in c507["boundary_restriction"]["components"]],
      "ambient_induced_boundary_evaluation_vector":boundary_order,
      "wirtinger_meridian_order":["m1","m2","m3"],
      "fully_oriented_meridian_evaluation_vector":meridian_order,
      "components":rows,
      "checks":{
        "stage507_cycles_match_stage435_coefficient_by_coefficient":True,
        "stage437_ambient_orientation_transport_verified":True,
        "all_three_ambient_cycle_signs_match_stage437":True,
        "ambient_boundary_vector_exactly_0_1_minus1":True,
        "wirtinger_order_vector_exactly_1_0_minus1":True
      },
      "interpretation":"For the fixed cochain convention and ambient orientation, the Massey representative evaluates as (1,0,-1) in the ordered meridian basis (m1,m2,m3). Reversing the global orientation reverses all entries.",
      "limitations":[
        "This is an exact cochain-level and homological orientation comparison on the certified semisimplicial compact core.",
        "It does not construct an ambient isotopy from this triangulation to a separately drawn link diagram.",
        "No new topological novelty or priority claim is made."
      ],
      "verifier":"scripts/borromean_stage508_oriented_massey_boundary_restriction.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("Stage 507/435 cycles match coefficient-by-coefficient: PASS")
    print("Stage 437 ambient orientation transport: PASS")
    print("Boundary order (m2,m1,m3):",boundary_order)
    print("Wirtinger order (m1,m2,m3):",meridian_order)
    print("Stage 508: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload,indent=2,sort_keys=True))
    print("CERTIFICATE_JSON_END")

if __name__=="__main__":
    main()
