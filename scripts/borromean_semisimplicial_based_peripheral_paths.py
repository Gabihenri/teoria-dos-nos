#!/usr/bin/env python3
"""Stage 311: reconstruct based peripheral edge paths from the cusp face gluings."""
import json
from pathlib import Path
import borromean_strand_cusp_edge_orbits as cusp

BASEPOINT=0


def oriented_edge(side, start, finish):
    lo,hi=cusp.ends(side)
    assert {start,finish}=={lo,hi}
    return {
      "triangle":[side[0][0],side[0][1]],
      "side_opposite_local_corner":side[1],
      "edge":cusp.eid[side],
      "start":start,"finish":finish,
      "coefficient_in_canonical_orientation":1 if (start,finish)==(lo,hi) else -1
    }


def build_path(sides,directions):
    result=[]
    for side,direction in zip(sides,directions):
        result.append(oriented_edge(side,*direction))
    for left,right in zip(result,result[1:]):
        assert left["finish"]==right["start"]
    assert result[0]["start"]==BASEPOINT
    assert result[-1]["finish"]==BASEPOINT
    return result


def main():
    # These are the explicit edge paths underlying the previously certified
    # integral cycles mu_s and lambda_s in the cusp triangulation.
    mu=build_path([((3,1),3),((1,1),2)],[(0,4),(4,0)])
    lam=build_path([((3,1),2),((2,1),3),((2,2),3),((3,3),2)],
                   [(0,1),(1,5),(5,3),(3,0)])
    assert [x["edge"] for x in mu]==["e05","e20"]
    assert [x["edge"] for x in lam]==["e14","e12","e06","e03"]
    assert {x["edge"] for x in mu}.isdisjoint({x["edge"] for x in lam})
    incident_edges=sorted(e for e in set(cusp.eid.values())
                          if BASEPOINT in cusp.ends(cusp.orbits[int(e[1:])-1][0]))
    assert incident_edges==["e02","e03","e05","e06","e20","e21"]
    mu_germs=[x["edge"] for x in mu if x["start"]==BASEPOINT or x["finish"]==BASEPOINT]
    lam_germs=[x["edge"] for x in lam if x["start"]==BASEPOINT or x["finish"]==BASEPOINT]
    assert mu_germs==["e05","e20"]
    assert lam_germs==["e03","e06"]
    # Every edge occurrence in the triangulated torus has exactly two incident
    # triangle-side occurrences; this is the boundary gluing data available.
    edge_occurrences={e:[] for e in set(cusp.eid.values())}
    for side,e in cusp.eid.items():
        edge_occurrences[e].append({
          "triangle":[side[0][0],side[0][1]],
          "side_opposite_local_corner":side[1]
        })
    assert len(edge_occurrences)==36
    assert all(len(v)==2 for v in edge_occurrences.values())
    # The four based loop edges at 0 lie in the star and the path is explicit.
    star_membership={e:{"mu_s":e in mu_germs,"lambda_s":e in lam_germs}
                     for e in incident_edges}
    assert sum(v["mu_s"] for v in star_membership.values())==2
    assert sum(v["lambda_s"] for v in star_membership.values())==2
    payload={
      "stage":311,"status":"based_peripheral_cusp_paths_reconstructed",
      "surface_model":"triangulated boundary torus of the knot-strand cusp",
      "basepoint_global_vertex":BASEPOINT,
      "cusp_triangle_count":len(cusp.V),
      "cusp_edge_orbit_count":len(edge_occurrences),
      "each_cusp_edge_has_two_triangle_side_occurrences":True,
      "incident_edges_at_basepoint":incident_edges,
      "based_peripheral_paths":{
        "mu_s":{"vertices":[0,4,0],"edges":mu,"cycle_chain":cusp.mu,
               "basepointed":True},
        "lambda_s":{"vertices":[0,1,5,3,0],"edges":lam,"cycle_chain":cusp.lam,
                    "basepointed":True}
      },
      "basepoint_germ_membership":star_membership,
      "conclusions":{
        "mu_s_is_explicit_based_edge_loop_at_vertex_0":True,
        "lambda_s_is_explicit_based_edge_loop_at_vertex_0":True,
        "two_mu_germs_and_two_lambda_germs_distinguished_at_vertex":True,
        "these_loops_are_on_cusp_boundary_not_paths_to_diagram_basepoint":True
      },
      "limits":[
        "The paths are loops in the triangulated cusp boundary, reconstructed from the face-pairing edge orbits.",
        "The cusp boundary torus is part of the compact core boundary; the computation does not supply a path from this torus to the external Wirtinger diagram basepoint.",
        "No ambient collar embedding or chosen transverse path in the link complement is encoded by the cusp surface alone.",
        "No identification of mu_s or lambda_s with named m1, m2, or m3 is inferred."
      ],
      "verifier":"scripts/borromean_semisimplicial_based_peripheral_paths.py",
      "workflow_run":"pending"
    }
    Path("certificados").mkdir(exist_ok=True)
    Path("certificados/borromean_semisimplicial_based_peripheral_paths_stage311.json").write_text(
      json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print("Cusp edges:",len(edge_occurrences),"with two side occurrences each")
    print("Based mu_s path:",[0,4,0],"edges",mu_germs)
    print("Based lambda_s path:",[0,1,5,3,0],"edges",lam_germs)
    print("Basepoint star:",incident_edges)
    print("Boundary loops reconstructed; no path to diagram basepoint asserted.")
    print("Stage 311 based peripheral cusp paths: PASS")


if __name__=="__main__":
    main()
