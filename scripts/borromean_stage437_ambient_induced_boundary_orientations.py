#!/usr/bin/env python3
"""Stage 437: transport the compact-core orientation to its three boundary tori."""
import json
from collections import defaultdict, deque
from pathlib import Path
import borromean_semisimplicial_core as core
import borromean_stage431_integral_boundary_h1_maps as stage431

ROOT=Path(__file__).resolve().parents[1]
C435=ROOT/"certificados/borromean_stage435_oriented_boundary_fundamental_cycles.json"
C436=ROOT/"certificados/borromean_stage436_torus_intersection_pairings.json"
OUT=ROOT/"certificados/borromean_stage437_ambient_induced_boundary_orientations.json"

def permutation_sign(values, target_order):
    pos={x:i for i,x in enumerate(target_order)}
    p=[pos[x] for x in values]
    inv=sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
    return -1 if inv%2 else 1

def tetrahedron_orientation_signs():
    adj=defaultdict(list)
    for tet,row in enumerate(core.ROWS):
        for face,raw in zip(core.FACES,row):
            target,image=core.parse(raw)
            source_order=list(map(int,face))
            target_order=sorted(map(int,image))
            mapping=core.complete_face_map(face,image)
            perm=permutation_sign([mapping[v] for v in source_order],target_order)
            i=next(v for v in range(4) if v not in source_order)
            j=next(v for v in range(4) if v not in target_order)
            factor=-((-1)**(i-j))*perm
            adj[tet].append((target,factor,(face,image,perm,i,j)))
    signs={}
    for seed in range(8):
        if seed in signs:continue
        signs[seed]=1;queue=deque([seed])
        while queue:
            a=queue.popleft()
            for b,factor,data in adj[a]:
                wanted=signs[a]*factor
                if b in signs:
                    assert signs[b]==wanted,("orientation obstruction",a,b,data,signs[b],wanted)
                else:
                    signs[b]=wanted;queue.append(b)
    assert len(signs)==8
    return signs

def main():
    c435=json.loads(C435.read_text());c436=json.loads(C436.read_text())
    assert c435["status"]=="verified_orientations_of_all_three_boundary_tori"
    assert c436["status"]=="verified_integral_torus_intersection_pairings"
    eps=tetrahedron_orientation_signs()
    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    bnd=stage431.boundary_roots(groups)
    comps=stage431.boundary_components(groups,root_of,bnd)
    outputs=[]
    for comp in comps:
        expected={}
        for f in comp["faces"]:
            flag=groups[f][0]
            tet=flag[0][0]
            v,e,T=flag
            assert v[1]=="v" and e[1]=="s" and T[1]=="T"
            u=T[2]
            assert v[2]==u and e[2]==u
            neighbors=sorted(x for x in range(4) if x!=u)
            a=v[3]
            endpoints=[e[3],e[4]]
            assert a in endpoints
            b=next(x for x in endpoints if x!=a)
            c=next(x for x in neighbors if x not in (a,b))
            # Orientation of the corner-cut face induced by the oriented
            # truncated tetrahedron is (-1)^(u+1)*epsilon_tet in ascending
            # neighbor order. The barycentric flag [vertex,edge,face]
            # contributes the sign of the ordered triple (a,b,c).
            tri_orientation=((-1)**(u+1))*eps[tet]
            expected[f]=tri_orientation*permutation_sign([a,b,c],neighbors)
        stage={int(f):int(s) for f,s in next(x for x in c435["components"] if x["boundary_component"]==comp["id"])["fundamental_cycle_triangle_signs"]}
        assert set(expected)==set(stage)
        ratios={stage[f]*expected[f] for f in expected}
        assert len(ratios)==1,(comp["id"],ratios)
        ratio=next(iter(ratios))
        prev=next(x for x in c436["components"] if x["boundary_component"]==comp["id"])
        old=prev["cup_evaluation_meridian_cup_longitude"]
        ambient_cup=old*ratio
        outputs.append({
          "boundary_component":comp["id"],
          "matched_wirtinger_meridian":prev["matched_wirtinger_meridian"],
          "ambient_tetrahedron_orientation_signs":eps,
          "stage435_to_ambient_boundary_orientation_ratio":ratio,
          "induced_boundary_fundamental_cycle_terms":[[f,int(expected[f])] for f in sorted(expected)],
          "cup_meridian_longitude_in_ambient_induced_orientation":ambient_cup,
          "intersection_matrix_ambient_orientation":[[0,ambient_cup],[-ambient_cup,0]],
          "checks":{"all_tetrahedra_orientable_compatibly":True,
            "induced_boundary_cycle_matches_stage435_up_to_global_sign":True,
            "ambient_boundary_orientation_is_coherent":True}
        })
    payload={
      "stage":437,"status":"verified_ambient_induced_orientations_on_all_boundary_tori",
      "source_stage435_workflow_run":c435["workflow_run"],
      "source_stage436_workflow_run":c436["workflow_run"],
      "tetrahedron_orientation_signs":eps,
      "components":outputs,
      "orientation_convention":"The orientation of each tetrahedron is propagated from tetrahedron 0 with sign +1. Across a paired face, the induced boundary orientations are required to be opposite under the face identification. The boundary orientation is the outward-normal-first orientation of the truncated tetrahedron.",
      "limitations":["The initial orientation of tetrahedron 0 is a global choice; reversing it reverses all boundary orientations and all intersection signs.","This determines homological intersection signs in the semisimplicial model, not a geometric isotopy to an independently oriented link diagram.","No based nonabelian peripheral conjugacy is established."],
      "verifier":"scripts/borromean_stage437_ambient_induced_boundary_orientations.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    for x in outputs:
        print("Boundary",x["boundary_component"],"orientation ratio",x["stage435_to_ambient_boundary_orientation_ratio"],
              "ambient cup(m,l)",x["cup_meridian_longitude_in_ambient_induced_orientation"],"— PASS")
    print("Tetrahedra orient consistently; all induced boundary orientations match — PASS")
    print("Stage 437: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload,indent=2,sort_keys=True))
    print("CERTIFICATE_JSON_END")

if __name__=="__main__":main()
