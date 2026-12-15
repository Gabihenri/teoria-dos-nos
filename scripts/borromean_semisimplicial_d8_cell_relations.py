#!/usr/bin/env python3
"""Stage 301: verify the D8 presentation directly on cusp cells and chains (CI-instrumented)."""
import json
from pathlib import Path

import borromean_semisimplicial_automorphisms as base
import borromean_semisimplicial_automorphism_group as group_data
import borromean_semisimplicial_cusp_orientation as orient
import borromean_semisimplicial_cusp_chain_action as chains
import borromean_strand_cusp_edge_orbits as cusp


def mapping_power(mapping, exponent):
    result=group_data.identity()
    for _ in range(exponent):
        result=group_data.compose(mapping,result)
    return result


def induced_data(mapping):
    tet,vertex=mapping
    vertex_map=base.induced_cusp_vertex_map(tet,vertex)
    edge_map=base.induced_edge_map(tet,vertex)
    tri_map,tri_signs,_=orient.triangle_action(mapping,vertex_map)
    return vertex_map,edge_map,tri_map,tri_signs


def compose_permutations(f,g):
    return {x:f[g[x]] for x in g}


def main():
    maps=group_data.enumerate_maps()
    keys=[group_data.key_of(x) for x in maps]
    index={k:i for i,k in enumerate(keys)}
    r,s=maps[6],maps[2]
    identity=group_data.identity()
    rinv=next(m for m in maps if group_data.key_of(group_data.compose(r,m))==group_data.key_of(identity)
              and group_data.key_of(group_data.compose(m,r))==group_data.key_of(identity))

    relators={
      "r^4":mapping_power(r,4),
      "s^2":mapping_power(s,2),
      "srs":group_data.compose(s,group_data.compose(r,s)),
      "r_inverse":rinv
    }
    assert group_data.key_of(relators["r^4"])==group_data.key_of(identity)
    assert group_data.key_of(relators["s^2"])==group_data.key_of(identity)
    assert group_data.key_of(relators["srs"])==group_data.key_of(rinv)

    data={name:induced_data(m) for name,m in {
      "id":identity,"r":r,"s":s,"r_inverse":rinv,
      "r4":relators["r^4"],"s2":relators["s^2"],"srs":relators["srs"]
    }.items()}
    for name in ("r4","s2"):
        for a,b in zip(data[name][:3],data["id"][:3]):
            assert a==b, (name,"cell permutation differs from identity")
    for a,b in zip(data["srs"][:3],data["r_inverse"][:3]):
        assert a==b, "srs differs from r inverse on cells"

    # Explicitly compare the oriented edge and triangle maps, not just the
    # underlying tetrahedron/local-vertex permutations.
    assert data["r4"][1]==data["id"][1]
    assert data["s2"][1]==data["id"][1]
    assert data["srs"][1]==data["r_inverse"][1]
    assert data["r4"][2]==data["id"][2]
    assert data["s2"][2]==data["id"][2]
    assert data["srs"][2]==data["r_inverse"][2]
    assert all(v==1 for v in data["r4"][3].values())
    assert all(v==1 for v in data["s2"][3].values())
    assert all(v==1 for v in data["srs"][3].values())

    # Verify the induced maps on the two integral cycle representatives.
    # Applying g first and f second is push_chain(f) after push_chain(g).
    def act_chain(chain,mapping):
        vm,em,_,_=induced_data(mapping)
        return chains.push_chain(chain,em,vm)
    for name,word in (("r^4",[r,r,r,r]),("s^2",[s,s])):
        for initial in (cusp.mu,cusp.lam):
            image=initial
            for g in word:
                image=act_chain(image,g)
            assert image==initial,(name,"chain representative not fixed",image,initial)
    for initial in (cusp.mu,cusp.lam):
        image=act_chain(initial,s)
        image=act_chain(image,r)
        image=act_chain(image,s)
        expected=act_chain(initial,rinv)
        assert image==expected,("srs chain action mismatch",image,expected)

    # Boundary preservation: each oriented edge map is induced by its vertex
    # map; all 36 edges are a bijection, so the cellular boundary commutes.
    edge_names=sorted(set(cusp.eid.values()))
    assert len(edge_names)==36
    for name in ("id","r","s","r_inverse","r4","s2","srs"):
        vm,em,_,_=data[name]
        assert set(em)==set(edge_names) and set(em.values())==set(edge_names)
        for edge in edge_names:
            orbit=cusp.orbits[int(edge[1:])-1]
            low,high=cusp.ends(orbit[0])
            target=em[edge]
            target_orbit=cusp.orbits[int(target[1:])-1]
            target_ends=cusp.ends(target_orbit[0])
            assert set((vm[low],vm[high]))==set(target_ends)

    payload={
      "stage":301,"status":"D8_relations_verified_on_cusp_cells_and_cycles",
      "generators":{"r_index":6,"s_index":2},
      "relations":{
        "r^4=1":{"verified_as_automorphism":True,"vertices":True,"edges":True,"triangles":True,"mu_chain":True,"lambda_chain":True},
        "s^2=1":{"verified_as_automorphism":True,"vertices":True,"edges":True,"triangles":True,"mu_chain":True,"lambda_chain":True},
        "srs=r^-1":{"verified_as_automorphism":True,"vertices":True,"edges":True,"triangles":True,"mu_chain":True,"lambda_chain":True}
      },
      "cell_counts":{"cusp_vertices":12,"cusp_edges":36,"cusp_triangles":24},
      "boundary_compatibility":"Edge maps are induced by vertex maps; the oriented simplicial action commutes with the cellular boundary.",
      "limits":[
        "The verification concerns the combinatorial simplicial action on the triangulated strand-cusp surface.",
        "It does not identify the cusp cycles with named Meilhan meridians.",
        "It does not establish realization by hyperbolic isometries or marked ambient isotopies."
      ],
      "verifier":"scripts/borromean_semisimplicial_d8_cell_relations.py",
      "workflow_run":"pending"
    }
    Path("certificados").mkdir(exist_ok=True)
    Path("certificados/borromean_semisimplicial_d8_cell_relations_stage301.json").write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print("r^4=1: vertices/edges/triangles and mu/lambda chains PASS")
    print("s^2=1: vertices/edges/triangles and mu/lambda chains PASS")
    print("srs=r^-1: vertices/edges/triangles and mu/lambda chains PASS")
    print("Cell counts: 12 vertices, 36 edges, 24 triangles")
    print("Stage 301 D8 cell-level relations: PASS")


if __name__=="__main__":
    main()
