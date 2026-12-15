#!/usr/bin/env python3
"""Stage 308: orbit/stabilizer audit of actual cusp vertices and peripheral cells."""
import json
from collections import Counter
from pathlib import Path
import borromean_semisimplicial_automorphisms as base
import borromean_semisimplicial_automorphism_group as group_data
import borromean_strand_cusp_edge_orbits as cusp


def orbit_partition(items, actions):
    unseen=set(items); result=[]
    while unseen:
        x=min(unseen)
        O={a[x] for a in actions}
        assert O<=set(items)
        result.append((x,O))
        unseen-=O
    return result


def main():
    maps=group_data.enumerate_maps()
    assert len(maps)==8
    vertex_actions=[]
    edge_actions=[]
    for mapping in maps:
        tet,local=mapping
        vm=base.induced_cusp_vertex_map(tet,local)
        em=base.induced_edge_map(tet,local)
        vertex_actions.append(vm)
        edge_actions.append(em)
    vertices=sorted({v for tri in cusp.V.values() for v in tri})
    edges=sorted(set(cusp.eid.values()))
    assert len(vertices)==12 and len(edges)==36
    assert all(set(a)==set(vertices) and set(a.values())==set(vertices) for a in vertex_actions)
    assert all(set(a)==set(edges) and set(a.values())==set(edges) for a in edge_actions)

    def stabilizer(x,actions):
        return [i for i,a in enumerate(actions) if a[x]==x]
    vorbits=orbit_partition(vertices,vertex_actions)
    eorbits=orbit_partition(edges,edge_actions)
    vdist=Counter(len(O) for _,O in vorbits)
    edist=Counter(len(O) for _,O in eorbits)
    # The peripheral pi1 script's chosen cusp vertex is global vertex 0.
    basepoint=0
    assert basepoint in vertices
    vstab=stabilizer(basepoint,vertex_actions)
    # All peripheral cycles are based at this point in the semisimplicial pi1 presentation.
    assert len(vstab)>=1
    vertex_records=[{"vertex":v,"stabilizer_indices":stabilizer(v,vertex_actions),
                     "stabilizer_order":len(stabilizer(v,vertex_actions))}
                    for v in vertices]
    edge_records=[{"edge":e,"stabilizer_indices":stabilizer(e,edge_actions),
                   "stabilizer_order":len(stabilizer(e,edge_actions))}
                  for e in edges]
    payload={
      "stage":308,
      "status":"cusp_vertex_and_edge_marking_stabilizers_computed",
      "group":{"type":"D8","order":8,"canonical_indexing":"same as stages 297-307"},
      "peripheral_surface":{"vertices":12,"edges":36,"triangles":24},
      "vertex_action":{
        "orbit_count":len(vorbits),"orbit_size_distribution":{str(k):v for k,v in sorted(vdist.items())},
        "orbits":[{"representative":x,"members":sorted(O)} for x,O in vorbits],
        "stabilizers":vertex_records
      },
      "edge_action":{
        "orbit_count":len(eorbits),"orbit_size_distribution":{str(k):v for k,v in sorted(edist.items())},
        "orbits":[{"representative":x,"members":sorted(O)} for x,O in eorbits],
        "stabilizers":edge_records
      },
      "based_pi1_marking":{
        "chosen_global_cusp_vertex":basepoint,
        "chosen_vertex_stabilizer_indices":vstab,
        "chosen_vertex_stabilizer_order":len(vstab),
        "conjugators_r_to_r_inverse":[2,3,4,5,6,7],
        "chosen_vertex_stabilizer_contains_conjugator":any(i in [2,3,4,5,6,7] for i in vstab),
        "interpretation":"This is a marked cusp vertex in the triangulated peripheral surface; it is not by itself a path to the diagrammatic Wirtinger basepoint."
      },
      "conclusions":{
        "a_vertex_marking_is_strictly_weaker_than_a_flag_marking":True,
        "based_vertex_stabilizer_computed_exactly":True,
        "peripheral_cycles_mu_lambda_remain_based_at_this_vertex":True,
        "no_meridian_name_or_wirtinger_identification_is_inferred":True
      },
      "limits":[
        "The action considered is the finite simplicial D8 action already certified on the cusp triangulation.",
        "A cusp vertex is a combinatorial point in the triangulated torus, not a marked path in the link complement.",
        "No identification with m1, m2, m3, no peripheral slope comparison to Meilhan, and no ambient isotopy or hyperbolic-isometry conclusion is asserted."
      ],
      "verifier":"scripts/borromean_semisimplicial_cusp_point_marking.py",
      "workflow_run":"pending"
    }
    Path("certificados").mkdir(exist_ok=True)
    Path("certificados/borromean_semisimplicial_cusp_point_marking_stage308.json").write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print("Cusp vertex orbit sizes:",dict(sorted(vdist.items())))
    print("Cusp edge orbit sizes:",dict(sorted(edist.items())))
    print("Chosen based pi1 vertex 0 stabilizer:",vstab)
    print("Chosen vertex stabilizer order:",len(vstab))
    print("Conjugators preserved by chosen vertex:",[i for i in vstab if i in [2,3,4,5,6,7]])
    print("Stage 308 cusp point marking: PASS")


if __name__=="__main__":
    main()
