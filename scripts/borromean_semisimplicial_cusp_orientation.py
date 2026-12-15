#!/usr/bin/env python3
"""Compute the simplicial action on oriented triangles of the strand cusp.

The orientation on the 24 cusp triangles is the coherent orientation
(face_sign) already propagated across all 36 edge pairings in
borromean_strand_cusp_edge_orbits.py. For each semisimplicial automorphism,
this script computes the induced permutation of triangle corners and the
orientation degree on every triangle, then compares it with det on H1.
"""
from itertools import permutations
import json
from pathlib import Path

import borromean_semisimplicial_automorphisms as base
import borromean_semisimplicial_automorphism_group as group_data
import borromean_strand_cusp_edge_orbits as cusp


def permutation_sign(p):
    inversions=sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
    return -1 if inversions%2 else 1


def enumerate_maps():
    table=base.pairing_table()
    maps={}
    for target in range(8):
        for perm in permutations(range(4)):
            result=base.propagate(target,perm,table)
            if result is None:
                continue
            tet,vertex=result
            key=tuple((tet[t],vertex[t]) for t in range(8))
            maps[key]=(tet,vertex)
    ordered=[maps[k] for k in sorted(maps)]
    assert len(ordered)==8
    return ordered


def triangle_action(mapping, vertex_map):
    tet_image,local_image=mapping
    action={}
    signs={}
    details=[]
    for source in sorted(cusp.V):
        tet,ideal_vertex=source
        assert ideal_vertex in (1,2,3)
        target=(tet_image[tet],local_image[tet][ideal_vertex])
        assert target in cusp.V
        source_ids=cusp.V[source]
        target_ids=cusp.V[target]
        mapped_ids=[vertex_map[x] for x in source_ids]
        assert set(mapped_ids)==set(target_ids),(source,target,mapped_ids,target_ids)
        perm=[target_ids.index(x) for x in mapped_ids]
        sign=cusp.face_sign[source]*permutation_sign(perm)*cusp.face_sign[target]
        action[source]=target
        signs[source]=sign
        details.append({
          "source_triangle":[tet,ideal_vertex],
          "target_triangle":[target[0],target[1]],
          "corner_permutation":perm,
          "orientation_sign":sign
        })
    assert len(action)==24 and len(set(action.values()))==24
    assert set(action.values())==set(cusp.V)
    return action,signs,details


def main():
    maps=enumerate_maps()
    indexed=group_data.enumerate_maps()
    assert [group_data.key_of(x) for x in maps]==[group_data.key_of(x) for x in indexed]
    table=base.pairing_table()
    cusps,cusp_of=base.ideal_cusp_partition(table)
    strand_id=next(i for i,g in enumerate(cusps) if len(g)==24)
    records=[]
    all_signs=set()
    for index,mapping in enumerate(maps):
        tet,vertex=mapping
        vertex_map=base.induced_cusp_vertex_map(tet,vertex)
        action,signs,details=triangle_action(mapping,vertex_map)
        local_signs=set(signs.values())
        assert len(local_signs)==1, (index,local_signs)
        degree=next(iter(local_signs))
        matrix=group_data.peripheral_matrix(mapping,cusps,cusp_of,strand_id)
        determinant=matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]
        assert determinant==degree,(index,determinant,degree,matrix)
        all_signs.add(degree)
        records.append({
          "canonical_automorphism_index":index,
          "triangle_permutation":[
            {"source":[a,b],"target":[c,d]}
            for (a,b),(c,d) in sorted(action.items())
          ],
          "orientation_signs_by_triangle":details,
          "surface_orientation_degree":degree,
          "peripheral_h1_matrix":[list(matrix[0]),list(matrix[1])],
          "determinant_h1":determinant
        })
    assert all_signs=={1},all_signs
    payload={
      "stage":299,
      "status":"oriented_cusp_triangle_action_certified",
      "surface":{
        "triangles":24,"edges":36,"vertices":12,"euler_characteristic":0,
        "orientation_source":"Coherent face_sign assignment propagated over all paired sides in borromean_strand_cusp_edge_orbits.py.",
        "coherent_orientation_verified":True
      },
      "automorphism_group_order":8,
      "triangle_action":{
        "all_24_triangles_permuted_bijectively":True,
        "orientation_degree_set":sorted(all_signs),
        "orientation_reversing_automorphisms":0,
        "orientation_preserving_automorphisms":8
      },
      "comparison":{
        "determinant_matches_local_surface_degree_for_every_automorphism":True,
        "possible_h1_matrices":[
          [[-1,0],[0,-1]],[[1,0],[0,1]]
        ],
        "determinant_of_both_matrices":1,
        "interpretation":"The -I action reverses both basis cycles but preserves the orientation of the torus; it is not an orientation-reversing map of the surface."
      },
      "automorphisms":records,
      "limits":[
        "Orientation is the coherent combinatorial orientation of the 24-triangle cusp surface.",
        "This certifies the induced simplicial action on this cusp surface, not an ambient isotopy classification or a hyperbolic-isometry realization.",
        "The cycles mu_s and lambda_s remain homology classes; no based pi1 meridian identification is added."
      ],
      "verifier":"scripts/borromean_semisimplicial_cusp_orientation.py",
      "workflow_run":"pending"
    }
    Path("certificados").mkdir(exist_ok=True)
    out=Path("certificados/borromean_semisimplicial_cusp_orientation_stage299.json")
    out.write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print("Oriented cusp triangles:",len(cusp.V))
    print("Automorphisms checked:",len(records))
    print("Orientation degrees:",sorted(all_signs))
    print("Orientation-reversing automorphisms: 0")
    print("det(H1) agrees with triangle orientation degree: PASS")
    print("Conclusion: -I on H1 reverses both cycles but preserves torus orientation.")


if __name__=="__main__":
    main()
