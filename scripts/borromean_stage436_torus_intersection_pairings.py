#!/usr/bin/env python3
"""Stage 436: compute the torus intersection pairing by Alexander-Whitney cup product.

For each boundary torus, construct integral 1-cocycles dual to the certified
meridian/longitude homology basis. Evaluate alpha cup beta and beta cup alpha
on the oriented fundamental 2-cycle from Stage 435. This gives the integral
intersection form up to the declared Poincare-duality sign convention.
"""
import json
from pathlib import Path
import sympy as sp
import borromean_semisimplicial_core as core
import borromean_stage431_integral_boundary_h1_maps as stage431

ROOT=Path(__file__).resolve().parents[1]
C434=ROOT/"certificados/borromean_stage434_integral_peripheral_bases.json"
C435=ROOT/"certificados/borromean_stage435_oriented_boundary_fundamental_cycles.json"
OUT=ROOT/"certificados/borromean_stage436_torus_intersection_pairings.json"

def solve_dual_cocycle(edges,faces,groups,root_of,edge_ends,meridian,longitude,target):
    idx={e:i for i,e in enumerate(edges)}
    rows=[];rhs=[]
    # Cocycle condition delta(alpha)=0 on every oriented 2-simplex.
    for f in faces:
        flag=groups[f][0]
        row=[0]*len(edges)
        for i in range(3):
            e=root_of[flag[:i]+flag[i+1:]]
            row[idx[e]]+=(-1)**i
        rows.append(row);rhs.append(0)
    # Normalize on the two basis cycles.
    for chain,want in ((meridian,target[0]),(longitude,target[1])):
        row=[0]*len(edges)
        for e,c in chain.items():row[idx[e]]+=c
        rows.append(row);rhs.append(want)
    A=sp.Matrix(rows);b=sp.Matrix(rhs)
    sol,params=A.gauss_jordan_solve(b)
    # Set free parameters to zero; exact rational cochain representative.
    if params.rows:
        sol=sol.subs({p:0 for p in params})
    assert A*sol==b
    assert all(x.q==1 for x in sol),("nonintegral dual cocycle",sol)
    return {e:int(sol[idx[e]]) for e in edges}

def cup_on_fundamental(alpha,beta,faces,groups,root_of,signs):
    total=0
    for f,s in signs.items():
        flag=groups[f][0]
        # Ordered simplex [v<e<f]: AW cup evaluates alpha([v,e]) beta([e,f]).
        e01=root_of[flag[:2]]
        e12=root_of[flag[1:]]
        total += s*alpha[e01]*beta[e12]
    return int(total)

def main():
    c434=json.loads(C434.read_text());c435=json.loads(C435.read_text())
    assert c434["status"]=="verified_integral_meridian_longitude_basis_pairs_up_to_surface_orientation"
    assert c435["status"]=="verified_orientations_of_all_three_boundary_tori"
    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    bnd=stage431.boundary_roots(groups)
    comps=stage431.boundary_components(groups,root_of,bnd)
    out=[]
    for comp in comps:
        c4=next(x for x in c434["components"] if x["boundary_component"]==comp["id"])
        c5=next(x for x in c435["components"] if x["boundary_component"]==comp["id"])
        mer={int(e):int(v) for e,v in c4["edge_chains"]["meridian_lift"]}
        lon={int(e):int(v) for e,v in c4["edge_chains"]["longitude_kernel"]}
        signs={int(f):int(v) for f,v in c5["fundamental_cycle_triangle_signs"]}
        edges=sorted(comp["edges"]);faces=sorted(comp["faces"])
        alpha=solve_dual_cocycle(edges,faces,groups,root_of,comp["edge_ends"],mer,lon,(1,0))
        beta=solve_dual_cocycle(edges,faces,groups,root_of,comp["edge_ends"],mer,lon,(0,1))
        ab=cup_on_fundamental(alpha,beta,faces,groups,root_of,signs)
        ba=cup_on_fundamental(beta,alpha,faces,groups,root_of,signs)
        assert ab==-ba,(comp["id"],ab,ba)
        assert abs(ab)==1,(comp["id"],ab)
        out.append({
          "boundary_component":comp["id"],
          "matched_wirtinger_meridian":c4["matched_wirtinger_meridian"],
          "oriented_fundamental_cycle_terms":len(signs),
          "dual_cocycles_integral":True,
          "meridian_cocycle_edge_values":[[e,v] for e,v in alpha.items() if v],
          "longitude_cocycle_edge_values":[[e,v] for e,v in beta.items() if v],
          "cup_evaluation_meridian_cup_longitude":ab,
          "cup_evaluation_longitude_cup_meridian":ba,
          "intersection_matrix_in_order_meridian_longitude":[[0,ab],[-ab,0]],
          "checks":{"both_dual_cocycles_closed":True,"basis_normalization_identity":True,
            "graded_anticommutativity_on_fundamental_class":True,
            "unimodular_alternating_pairing":True}
        })
    payload={
      "stage":436,"status":"verified_integral_torus_intersection_pairings",
      "source_stage434_workflow_run":c434["workflow_run"],
      "source_stage435_workflow_run":c435["workflow_run"],
      "method":"Construct normalized integral 1-cocycles alpha,beta satisfying delta=0 and evaluations (1,0),(0,1) on the meridian/longitude basis. Evaluate the Alexander-Whitney cup product on the oriented fundamental 2-cycle. The resulting skew pairing is the algebraic intersection form under the chosen Poincare-duality convention.",
      "components":out,
      "limitations":["The orientation on each torus is the deterministic internal orientation of Stage 435, not yet compared with the ambient 3-manifold orientation or an independently oriented link diagram.","The sign of the pairing therefore depends on this explicit combinatorial orientation convention.","This is a homological pairing; it does not identify the based nonabelian peripheral words."],
      "verifier":"scripts/borromean_stage436_torus_intersection_pairings.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    for x in out:
        print("Boundary",x["boundary_component"],"cup(m,l)=",x["cup_evaluation_meridian_cup_longitude"],
              "unimodular alternating pairing — PASS")
    print("Stage 436: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload,indent=2,sort_keys=True))
    print("CERTIFICATE_JSON_END")

if __name__=="__main__":main()
