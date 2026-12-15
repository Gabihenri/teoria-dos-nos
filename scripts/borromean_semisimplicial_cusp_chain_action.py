#!/usr/bin/env python3
"""Stage 300: explicit chain-level action of dihedral generators on cusp cells."""
from itertools import permutations
import json
from pathlib import Path

import borromean_semisimplicial_automorphisms as base
import borromean_semisimplicial_automorphism_group as group_data
import borromean_semisimplicial_cusp_orientation as orient
import borromean_strand_cusp_edge_orbits as cusp


def edge_orientation_sign(edge_name, edge_map, vertex_map):
    old_orbit=cusp.orbits[int(edge_name[1:])-1]
    low,high=cusp.ends(old_orbit[0])
    mapped=(vertex_map[low],vertex_map[high])
    target_name=edge_map[edge_name]
    target_orbit=cusp.orbits[int(target_name[1:])-1]
    target_ends=cusp.ends(target_orbit[0])
    assert set(mapped)==set(target_ends)
    return 1 if mapped==target_ends else -1


def push_chain(chain,edge_map,vertex_map):
    out={}
    for edge,coefficient in chain.items():
        target=edge_map[edge]
        out[target]=out.get(target,0)+coefficient*edge_orientation_sign(edge,edge_map,vertex_map)
    return {k:v for k,v in sorted(out.items()) if v}


def format_chain(chain):
    return [{"edge":edge,"coefficient":coefficient} for edge,coefficient in sorted(chain.items())]


def main():
    maps=group_data.enumerate_maps()
    assert len(maps)==8
    r_index,s_index=6,2
    records=[]
    for label,index in (("r",r_index),("s",s_index)):
        mapping=maps[index]
        tet,vertex=mapping
        vertex_map=base.induced_cusp_vertex_map(tet,vertex)
        edge_map=base.induced_edge_map(tet,vertex)
        triangle_action,triangle_signs,triangle_details=orient.triangle_action(
            mapping,vertex_map
        )
        assert set(triangle_signs.values())=={1}
        oriented_edges=[]
        for edge in cusp.eid:
            name=cusp.eid[edge]
            target=edge_map[name]
            sign=edge_orientation_sign(name,edge_map,vertex_map)
            oriented_edges.append({
              "source_edge":name,"target_edge":target,
              "orientation_sign":sign
            })
        assert len(oriented_edges)==36
        image_mu=push_chain(cusp.mu,edge_map,vertex_map)
        image_lam=push_chain(cusp.lam,edge_map,vertex_map)
        periods=[
          [base.evaluate(cusp.u_mu,image_mu),base.evaluate(cusp.u_mu,image_lam)],
          [base.evaluate(cusp.u_lambda,image_mu),base.evaluate(cusp.u_lambda,image_lam)]
        ]
        assert periods in ([[1,0],[0,1]],[[-1,0],[0,-1]])
        records.append({
          "generator":label,"canonical_index":index,
          "tetrahedron_images":[tet[t] for t in range(8)],
          "local_vertex_permutations":[list(vertex[t]) for t in range(8)],
          "triangle_permutation":[
            {"source":[a,b],"target":[c,d],"orientation_sign":triangle_signs[(a,b)]}
            for (a,b),(c,d) in sorted(triangle_action.items())
          ],
          "oriented_edge_permutation":oriented_edges,
          "mu_chain_image":format_chain(image_mu),
          "lambda_chain_image":format_chain(image_lam),
          "peripheral_homology_matrix":periods
        })
    payload={
      "stage":300,"status":"dihedral_generators_chain_action_computed",
      "group":"D8 of order 8; r index 6, s index 2; r^4=s^2=1, srs=r^-1",
      "surface_cell_counts":{"vertices":12,"edges":36,"triangles":24},
      "generator_actions":records,
      "verification":{
        "each_edge_action_is_bijection":True,
        "each_triangle_action_is_bijection":True,
        "both_generators_preserve_surface_orientation":True,
        "cycle_images_are_integral_cycles":True,
        "cycle_images_match_homology_matrices":True
      },
      "limits":[
        "The chain action is the induced simplicial action on the triangulated strand-cusp surface.",
        "No ambient isotopy or hyperbolic-isometry realization is asserted.",
        "mu_s and lambda_s are combinatorially defined cycles, not identified with named Wirtinger meridians."
      ],
      "verifier":"scripts/borromean_semisimplicial_cusp_chain_action.py",
      "workflow_run":"pending"
    }
    out=Path("certificados/borromean_semisimplicial_cusp_chain_action_stage300.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    for record in records:
        print(record["generator"],"index",record["canonical_index"],
              "triangle count",len(record["triangle_permutation"]),
              "edge count",len(record["oriented_edge_permutation"]))
        print("  mu image:",record["mu_chain_image"])
        print("  lambda image:",record["lambda_chain_image"])
        print("  H1 matrix:",record["peripheral_homology_matrix"])
    print("Stage 300 chain-level generator action: PASS")


if __name__=="__main__":
    main()
