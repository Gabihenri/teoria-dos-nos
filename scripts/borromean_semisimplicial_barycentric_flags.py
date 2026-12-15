#!/usr/bin/env python3
"""Stage 306: barycentric-flag action and conjugacy of r and r^{-1}."""
import json
from collections import defaultdict
from pathlib import Path

import borromean_semisimplicial_automorphisms as base
import borromean_semisimplicial_automorphism_group as group_data
import borromean_semisimplicial_cusp_orientation as orient
import borromean_semisimplicial_cusp_chain_action as chain_data
import borromean_strand_cusp_edge_orbits as cusp


def cycle_lengths(mapping):
    unseen=set(mapping)
    out=[]
    while unseen:
        start=min(unseen)
        x=start
        n=0
        while x in unseen:
            unseen.remove(x)
            x=mapping[x]
            n+=1
        assert x==start
        out.append(n)
    return sorted(out)


def induced_flag_action(mapping):
    tet,local=mapping
    vm=base.induced_cusp_vertex_map(tet,local)
    em=base.induced_edge_map(tet,local)
    tm,ts,_=orient.triangle_action(mapping,vm)
    flags=[]
    for triangle in sorted(cusp.V):
        for side in cusp.labels(triangle):
            edge=cusp.eid[(triangle,side)]
            endpoints=cusp.ends(((triangle,side)) )
            for vertex in endpoints:
                flags.append((vertex,edge,triangle))
    flags=sorted(set(flags))
    assert len(flags)==144

    action={}
    for vertex,edge,triangle in flags:
        image=(vm[vertex],em[edge],tm[triangle])
        action[(vertex,edge,triangle)]=image
    assert set(action)==set(flags)
    assert set(action.values())==set(flags)
    return action,flags


def compose_maps(f,g):
    # Function composition f after g.
    return {x:f[g[x]] for x in g}


def main():
    maps=group_data.enumerate_maps()
    keys=[group_data.key_of(x) for x in maps]
    index={k:i for i,k in enumerate(keys)}
    identity=index[group_data.key_of(group_data.identity())]
    multiplication=[
        [index[group_data.key_of(group_data.compose(f,g))] for g in maps]
        for f in maps
    ]
    r,s=6,2
    rinv=next(i for i in range(8)
        if multiplication[r][i]==identity and multiplication[i][r]==identity)
    assert rinv==7
    assert multiplication[s][multiplication[r][s]]==rinv

    actions=[]
    flags=None
    for mapping in maps:
        action,current_flags=induced_flag_action(mapping)
        if flags is None:
            flags=current_flags
        else:
            assert current_flags==flags
        actions.append(action)

    # Verify the group relation on all 144 barycentric 2-simplices (flags).
    srs=compose_maps(actions[s],compose_maps(actions[r],actions[s]))
    assert srs==actions[rinv]
    assert compose_maps(actions[r],actions[rinv])=={x:x for x in flags}
    assert compose_maps(actions[rinv],actions[r])=={x:x for x in flags}

    profiles={str(i):cycle_lengths(actions[i]) for i in (r,rinv)}
    assert profiles[str(r)]==profiles[str(rinv)]
    assert len(profiles[str(r)])==36 and set(profiles[str(r)])=={4}

    # The conjugating reflection itself is explicit on the flag set.
    # Thus r and r^{-1} are conjugate as permutations of the barycentric
    # subdivision, not merely equal in cycle type.
    conjugator=actions[s]
    assert compose_maps(conjugator,compose_maps(actions[r],conjugator))==actions[rinv]
    assert conjugator==actions[s] and compose_maps(conjugator,conjugator)=={x:x for x in flags}

    # Enumerate barycentric simplices in dimensions 0,1,2.
    # A barycentric vertex is an original cell; an edge is a comparable
    # pair of cells; a 2-simplex is a complete flag.
    bary_vertices=set()
    bary_edges=set()
    for v,e,t in flags:
        bary_vertices.update({("v",v),("e",e),("t",t)})
        bary_edges.update({(("v",v),("e",e)),(("v",v),("t",t)),(("e",e),("t",t))})
    assert len(bary_vertices)==12+36+24==72
    assert len(bary_edges)==72+72+72==216
    assert len(flags)==144

    payload={
      "stage":306,
      "status":"barycentric_flag_action_and_r_inverse_conjugacy_verified",
      "barycentric_subdivision":{
        "vertices":len(bary_vertices),
        "edges":len(bary_edges),
        "triangles":len(flags),
        "flags":len(flags),
        "construction":"A flag is (original vertex, incident edge, incident triangle); dimensions are strictly increasing."
      },
      "group":{
        "type":"D8","order":8,"identity_index":identity,
        "r_index":r,"s_index":s,"r_inverse_index":rinv,
        "relation_srs_equals_r_inverse":True
      },
      "r_and_inverse":{
        "r_flag_cycle_lengths":profiles[str(r)],
        "r_inverse_flag_cycle_lengths":profiles[str(rinv)],
        "both_have_36_cycles_of_length_4":True,
        "conjugating_reflection_index":s,
        "conjugacy_verified_on_all_144_flags":True,
        "permutation_equality_srs_equals_r_inverse":True
      },
      "interpretation":{
        "r_and_r_inverse_are_conjugate_in_D8":True,
        "no_conjugacy_invariant_of_the_unmarked_D8_action_can_distinguish_them":True,
        "a_distinction_would_require_additional_marking_not_preserved_by_the_conjugator":True
      },
      "verification":{
        "all_flag_maps_are_bijections":True,
        "r_times_r_inverse_identity":True,
        "r_inverse_times_r_identity":True,
        "barycentric_cell_counts_verified":True
      },
      "limits":[
        "This is the induced combinatorial action on the barycentric subdivision of the strand-cusp triangulation.",
        "The conjugacy is internal to the eight-element simplicial automorphism group.",
        "No hyperbolic-isometry realization, marked ambient isotopy, or identification with Meilhan meridians is asserted."
      ],
      "verifier":"scripts/borromean_semisimplicial_barycentric_flags.py",
      "workflow_run":"pending"
    }
    Path("certificados").mkdir(exist_ok=True)
    Path("certificados/borromean_semisimplicial_barycentric_flags_stage306.json").write_text(
        json.dumps(payload,indent=2)+"\\n",encoding="utf-8")
    print("Barycentric subdivision cells: V=72, E=216, F=144")
    print("Flag count:",len(flags))
    print("r flag cycle lengths:",profiles[str(r)])
    print("r^-1 flag cycle lengths:",profiles[str(rinv)])
    print("s r s = r^-1 on all 144 flags: PASS")
    print("r and r^-1 are conjugate in D8: PASS")
    print("Stage 306 barycentric flag action: PASS")


if __name__=="__main__":
    main()
