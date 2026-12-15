#!/usr/bin/env python3
"""Stage 435: orient the three combinatorial boundary tori coherently.

Propagate triangle signs across shared edges in each boundary component.
The resulting signed sum is an integral fundamental 2-cycle. The initial
triangle sign is fixed deterministically only to choose one of the two
possible orientations; no ambient link orientation is inferred.
"""
import json
from collections import defaultdict, deque
from pathlib import Path
import borromean_semisimplicial_core as core
import borromean_stage431_integral_boundary_h1_maps as stage431

ROOT=Path(__file__).resolve().parents[1]
C434=ROOT/"certificados/borromean_stage434_integral_peripheral_bases.json"
OUT=ROOT/"certificados/borromean_stage435_oriented_boundary_fundamental_cycles.json"

def main():
    cert=json.loads(C434.read_text())
    assert cert["status"]=="verified_integral_meridian_longitude_basis_pairs_up_to_surface_orientation"
    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    bnd=stage431.boundary_roots(groups)
    comps=stage431.boundary_components(groups,root_of,bnd)
    results=[]
    for comp in comps:
        incidences=defaultdict(list)
        for face in comp["faces"]:
            flag=groups[face][0]
            for i in range(3):
                edge=root_of[flag[:i]+flag[i+1:]]
                incidences[edge].append((face,(-1)**i))
        assert set(incidences)==set(comp["edges"])
        for edge,items in incidences.items():
            assert len(items)==2,(comp["id"],edge,items)
            assert items[0][0]!=items[1][0]
        signs={}
        adjacency=defaultdict(list)
        for edge,items in incidences.items():
            (f,a),(g,b)=items
            # a*s_f + b*s_g = 0, hence s_g = -a*b*s_f.
            factor=-a*b
            adjacency[f].append((g,factor,edge))
            adjacency[g].append((f,factor,edge))
        components=0
        for seed in sorted(comp["faces"]):
            if seed in signs:continue
            components+=1;signs[seed]=1;queue=deque([seed])
            while queue:
                f=queue.popleft()
                for g,factor,edge in adjacency[f]:
                    wanted=signs[f]*factor
                    if g in signs:
                        assert signs[g]==wanted,("nonorientable/inconsistent",comp["id"],edge,f,g)
                    else:
                        signs[g]=wanted;queue.append(g)
        assert components==1,(comp["id"],components)
        boundary=defaultdict(int)
        for face,sgn in signs.items():
            flag=groups[face][0]
            for i in range(3):
                edge=root_of[flag[:i]+flag[i+1:]]
                boundary[edge]+=sgn*((-1)**i)
        assert all(v==0 for v in boundary.values())
        fundamental=[[f,int(signs[f])] for f in sorted(signs)]
        results.append({
          "boundary_component":comp["id"],
          "matched_wirtinger_meridian":next(x["matched_wirtinger_meridian"] for x in cert["components"] if x["boundary_component"]==comp["id"]),
          "vertices":len(comp["vertices"]),"edges":len(comp["edges"]),"triangles":len(comp["faces"]),
          "edge_incidence_count_min":min(map(len,incidences.values())),
          "edge_incidence_count_max":max(map(len,incidences.values())),
          "orientation_components":components,
          "fundamental_cycle_triangle_signs":fundamental,
          "checks":{"every_edge_has_two_distinct_incident_triangles":True,
            "orientation_propagation_consistent":True,"surface_connected":True,
            "fundamental_2_chain_has_zero_boundary_integrally":True}
        })
    payload={
      "stage":435,"status":"verified_orientations_of_all_three_boundary_tori",
      "source_stage434_workflow_run":cert["workflow_run"],
      "components":results,
      "orientation_convention":"For each connected boundary torus, the lexicographically first triangle is assigned coefficient +1 and signs are propagated by cancellation across every shared edge. This selects an orientation internally, not the ambient-induced orientation.",
      "conclusions":["All three boundary triangulations admit coherent orientations.","Each signed sum of triangles is an integral fundamental 2-cycle.","The absolute sign relative to an independently oriented link component remains unnormalized."],
      "limitations":["No comparison with ambient 3-manifold orientation is made.","No meridian-longitude intersection pairing is evaluated in this stage.","No nonabelian peripheral-word identification is made."],
      "verifier":"scripts/borromean_stage435_oriented_boundary_fundamental_cycles.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    for row in results:
        print("Boundary",row["boundary_component"],"faces",row["triangles"],
              "connected orientation and integral fundamental cycle — PASS")
    print("Stage 435: PASS")
    print("CERTIFICATE_JSON_BEGIN")
    print(json.dumps(payload,indent=2,sort_keys=True))
    print("CERTIFICATE_JSON_END")

if __name__=="__main__":main()
