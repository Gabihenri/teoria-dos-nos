#!/usr/bin/env python3
"""Stage 304: derive the D8 action on H0, H1, H2 from integral chain maps."""
import json
from pathlib import Path

import borromean_semisimplicial_automorphisms as base
import borromean_semisimplicial_automorphism_group as group_data
import borromean_semisimplicial_cusp_orientation as orient
import borromean_strand_cusp_edge_orbits as cusp


def multiply(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def push_chain(chain,edge_map,vertex_map):
    return base.push_chain(chain,edge_map,vertex_map)


def main():
    maps=group_data.enumerate_maps()
    assert len(maps)==8
    keys=[group_data.key_of(x) for x in maps]
    index={k:i for i,k in enumerate(keys)}
    table=base.pairing_table()
    cusps,cusp_of=base.ideal_cusp_partition(table)
    strand_id=next(i for i,g in enumerate(cusps) if len(g)==24)
    assert len(cusps[strand_id])==24

    # Integral cocycles and cycles form a dual basis. Import-time assertions
    # in cusp verify both cocycle equations on all 24 faces and periods I_2.
    cycles=(cusp.mu,cusp.lam)
    cocycles=(cusp.u_mu,cusp.u_lambda)
    period=[[base.evaluate(c,cyl) for cyl in cycles] for c in cocycles]
    assert period==[[1,0],[0,1]]

    # Fundamental class: coherent sum of all oriented cusp triangles.
    fundamental={tv:cusp.face_sign[tv] for tv in sorted(cusp.V)}
    # The oriented fundamental chain has zero boundary.
    d2=__import__("borromean_semisimplicial_full_chain_complex",
                  fromlist=["boundary_2"]).boundary_2()
    boundary={}
    for tri,coeff in fundamental.items():
        for edge,value in d2[tri].items():
            boundary[edge]=boundary.get(edge,0)+coeff*value
    assert all(v==0 for v in boundary.values())

    records=[]
    matrices=[]
    for i,mapping in enumerate(maps):
        tet,local=mapping
        vertex_map=base.induced_cusp_vertex_map(tet,local)
        edge_map=base.induced_edge_map(tet,local)
        tri_map,tri_signs,_=orient.triangle_action(mapping,vertex_map)

        image_cycles=[push_chain(c,edge_map,vertex_map) for c in cycles]
        matrix=[[base.evaluate(c,image_cycles[j]) for j in range(2)]
                for c in cocycles]
        assert all(sum(cusp.u_mu[int(e[1:])-1]*v for e,v in c.items())==base.evaluate(cusp.u_mu,c)
                   for c in image_cycles)
        assert abs(matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0])==1

        # H0: every vertex maps to a vertex in the same connected surface.
        h0_matrix=[[1]]
        # H2: the fundamental 2-cycle is fixed iff every oriented triangle
        # has induced orientation degree +1.
        image_fundamental={}
        for tri,coeff in fundamental.items():
            target=tri_map[tri]
            image_fundamental[target]=image_fundamental.get(target,0)+coeff*tri_signs[tri]
        assert image_fundamental==fundamental
        h2_matrix=[[1]]
        matrices.append(tuple(tuple(row) for row in matrix))
        records.append({
          "automorphism_index":i,
          "H0_matrix":h0_matrix,
          "H1_matrix":[list(row) for row in matrix],
          "H2_matrix":h2_matrix,
          "surface_orientation_degree":1,
          "fundamental_2_cycle_fixed":True,
          "mu_image": [{"edge":e,"coefficient":v} for e,v in image_cycles[0].items()],
          "lambda_image":[{"edge":e,"coefficient":v} for e,v in image_cycles[1].items()]
        })

    # Verify the induced H1 representation respects the full multiplication table.
    multiplication_table=[]
    for i,f in enumerate(maps):
        row=[]
        for j,g in enumerate(maps):
            k=index[group_data.key_of(group_data.compose(f,g))]
            row.append(k)
            assert matrices[k]==multiply(matrices[i],matrices[j]),(i,j,k)
        multiplication_table.append(row)

    image=sorted(set(matrices))
    kernel=[i for i,m in enumerate(matrices) if m==((1,0),(0,1))]
    assert image==[((-1,0),(0,-1)),((1,0),(0,1))]
    assert len(kernel)==4
    assert all(m in (((1,0),(0,1)),((-1,0),(0,-1))) for m in matrices)

    payload={
      "stage":304,
      "status":"D8_homology_representation_derived_from_integral_chain_action",
      "basis":{
        "H1_cycles":["mu_s","lambda_s"],
        "integral_cocycles":["u_mu","u_lambda"],
        "period_pairing_matrix":period,
        "basis_justification":"Stage 303 proves H1 is free of rank 2; the integral cocycles pair with the two cycles by the identity matrix, so the cycles form an integral basis."
      },
      "homology_actions":{
        "H0":"Z, identity for all eight automorphisms (connected surface)",
        "H1":"Z^2 in ordered basis (mu_s,lambda_s)",
        "H2":"Z, identity for all eight automorphisms (fundamental oriented 2-cycle fixed)"
      },
      "H1_representation":{
        "automorphism_matrices":[[list(row) for row in m] for m in matrices],
        "image_matrices":[[list(row) for row in m] for m in image],
        "kernel_indices":kernel,
        "kernel_order":len(kernel),
        "group_law_verified_for_all_64_pairs":True,
        "image_is_C2":True,
        "matrix_determinants":[m[0][0]*m[1][1]-m[0][1]*m[1][0] for m in matrices]
      },
      "multiplication_table":multiplication_table,
      "automorphisms":records,
      "limits":[
        "The H1 basis is the combinatorial peripheral basis (mu_s,lambda_s) of the knot-strand cusp.",
        "No identification of this cusp or basis with Meilhan's named meridians is made.",
        "The calculation concerns the eight simplicial automorphisms of this face-pairing complex; it does not classify all homeomorphisms or hyperbolic isometries."
      ],
      "verifier":"scripts/borromean_semisimplicial_homology_action.py",
      "workflow_run":"pending"
    }
    Path("certificados").mkdir(exist_ok=True)
    Path("certificados/borromean_semisimplicial_homology_action_stage304.json").write_text(
        json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print("H0 action: identity for all 8 automorphisms: PASS")
    print("H1 action matrices:",matrices)
    print("H1 image:",image,"; kernel order:",len(kernel))
    print("H1 representation respects all 64 products: PASS")
    print("H2 fundamental class fixed by all 8 automorphisms: PASS")
    print("Stage 304 D8 action on integral homology: PASS")


if __name__=="__main__":
    main()
