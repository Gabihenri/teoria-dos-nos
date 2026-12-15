#!/usr/bin/env python3
"""Stage 309: local enrichment of the peripheral base vertex by incident cells."""
import json
from collections import Counter
from pathlib import Path
import borromean_semisimplicial_automorphisms as base
import borromean_semisimplicial_automorphism_group as group_data
import borromean_semisimplicial_cusp_orientation as orient
import borromean_semisimplicial_cusp_chain_action as chain_data
import borromean_strand_cusp_edge_orbits as cusp

CONJUGATORS=[2,3,4,5,6,7]
BASEPOINT=0


def main():
    maps=group_data.enumerate_maps()
    assert len(maps)==8
    actions=[]
    for mapping in maps:
        tet,local=mapping
        vm=base.induced_cusp_vertex_map(tet,local)
        em=base.induced_edge_map(tet,local)
        tm,ts,_=orient.triangle_action(mapping,vm)
        actions.append({"v":vm,"e":em,"t":tm,"ts":ts})

    triangles=sorted(cusp.V)
    edges=sorted(set(cusp.eid.values()))
    vertices=sorted({v for triangle_vertices in cusp.V.values() for v in triangle_vertices})
    assert BASEPOINT in vertices
    incident_edges=sorted(e for e in edges if BASEPOINT in cusp.ends(cusp.orbits[int(e[1:])-1][0]))
    incident_triangles=sorted(t for t in triangles if BASEPOINT in cusp.V[t])
    assert incident_edges and incident_triangles

    def stab(predicate):
        return [i for i,a in enumerate(actions) if predicate(a)]
    point_stab=stab(lambda a:a["v"][BASEPOINT]==BASEPOINT)
    point_edge=[]
    for e in incident_edges:
        indices=stab(lambda a,e=e:a["v"][BASEPOINT]==BASEPOINT and a["e"][e]==e)
        old_orbit=cusp.orbits[int(e[1:])-1]
        lo,hi=cusp.ends(old_orbit[0])
        signs=[]
        for i in indices:
            mapped=(actions[i]["v"][lo],actions[i]["v"][hi])
            signs.append(1 if mapped==(lo,hi) else -1)
        point_edge.append({"edge":e,"stabilizer_indices":indices,
                           "stabilizer_order":len(indices),
                           "edge_orientation_signs_on_stabilizer":signs,
                           "contains_conjugator":any(i in CONJUGATORS for i in indices)})
    point_sector=[]
    for t in incident_triangles:
        indices=stab(lambda a,t=t:a["v"][BASEPOINT]==BASEPOINT and a["t"][t]==t)
        point_sector.append({"triangle":list(t),"stabilizer_indices":indices,
                             "stabilizer_order":len(indices),
                             "contains_conjugator":any(i in CONJUGATORS for i in indices)})
    flags=[]
    for e in incident_edges:
        for t in incident_triangles:
            if e in [cusp.eid[(t,side)] for side in cusp.labels(t)]:
                indices=stab(lambda a,e=e,t=t:a["v"][BASEPOINT]==BASEPOINT and
                             a["e"][e]==e and a["t"][t]==t)
                flags.append({"vertex":BASEPOINT,"edge":e,"triangle":list(t),
                              "stabilizer_indices":indices,"stabilizer_order":len(indices),
                              "contains_conjugator":any(i in CONJUGATORS for i in indices)})
    # The ordered peripheral basis is fixed exactly by the kernel of the H1 action.
    basis_fixed=[i for i,a in enumerate(actions)
                 if all(a["e"][edge]==edge for edge in [])]  # populated via certified chain action below
    chain_records={}
    for i,mapping in enumerate(maps):
        tet,local=mapping
        vm=base.induced_cusp_vertex_map(tet,local)
        em=base.induced_edge_map(tet,local)
        mu=base.push_chain(cusp.mu,em,vm)
        lam=base.push_chain(cusp.lam,em,vm)
        matrix=[[base.evaluate(cusp.u_mu,mu),base.evaluate(cusp.u_mu,lam)],
                [base.evaluate(cusp.u_lambda,mu),base.evaluate(cusp.u_lambda,lam)]]
        chain_records[i]=matrix
    basis_fixed=[i for i,m in chain_records.items() if m==[[1,0],[0,1]]]
    basis_setwise=[i for i,m in chain_records.items() if m in ([[1,0],[0,1]],[[-1,0],[0,-1]])]
    point_basis=[i for i in point_stab if i in basis_fixed]
    point_basis_conjugators=[i for i in point_basis if i in CONJUGATORS]

    payload={
      "stage":309,"status":"basepoint_local_enrichment_stabilizers_computed",
      "group":{"type":"D8","order":8,"conjugators_r_to_r_inverse":CONJUGATORS},
      "basepoint":BASEPOINT,
      "incident_cell_counts":{"edges":len(incident_edges),"triangles":len(incident_triangles),"flags":len(flags)},
      "point_stabilizer":point_stab,
      "point_edge_stabilizers":point_edge,
      "point_sector_stabilizers":point_sector,
      "point_edge_triangle_flag_stabilizers":flags,
      "peripheral_homology_action":{
        "ordered_basis_fixed_indices":basis_fixed,
        "unordered_sign_basis_preserved_indices":basis_setwise,
        "point_stabilizer_intersect_ordered_basis_fixed":point_basis,
        "remaining_conjugators_after_point_and_ordered_basis":point_basis_conjugators,
        "matrices_by_group_index":{str(i):m for i,m in chain_records.items()}
      },
      "conclusions":{
        "point_alone_leaves_conjugator":any(i in CONJUGATORS for i in point_stab),
        "some_incident_edge_marking_removes_all_conjugators":any(not x["contains_conjugator"] for x in point_edge),
        "some_incident_sector_marking_removes_all_conjugators":any(not x["contains_conjugator"] for x in point_sector),
        "complete_flag_marking_removes_all_conjugators":all(not x["contains_conjugator"] for x in flags),
        "homology_basis_is_not_a_pointed_path_marking":True,
        "no_wirtinger_meridian_identification_is_inferred":True
      },
      "limits":[
        "Stabilizers refer only to the finite simplicial D8 action on the triangulated strand-cusp surface.",
        "An incident edge or triangle is combinatorial local data, not a path in the link complement.",
        "The ordered cycles (mu_s,lambda_s) are the previously certified combinatorial peripheral basis; no identification with named Wirtinger meridians is made.",
        "No marked ambient isotopy or hyperbolic-isometry realization is asserted."
      ],
      "verifier":"scripts/borromean_semisimplicial_basepoint_local_enrichment.py",
      "workflow_run":"pending"
    }
    assert len(flags)>0
    Path("certificados").mkdir(exist_ok=True)
    Path("certificados/borromean_semisimplicial_basepoint_local_enrichment_stage309.json").write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print("Point stabilizer:",point_stab)
    print("Incident edges:",incident_edges)
    print("Point-edge stabilizers:",[(x["edge"],x["stabilizer_indices"]) for x in point_edge])
    print("Incident sectors:",[(x["triangle"],x["stabilizer_indices"]) for x in point_sector])
    print("Complete flags:",len(flags),"; nontrivial stabilizers:",sum(bool(x["stabilizer_order"]>1) for x in flags))
    print("Ordered peripheral basis fixed indices:",basis_fixed)
    print("Point stabilizer intersect ordered basis fixed:",point_basis)
    print("Stage 309 local basepoint enrichment: PASS")


if __name__=="__main__":
    main()
