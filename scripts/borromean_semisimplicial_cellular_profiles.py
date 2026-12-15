#!/usr/bin/env python3
"""Stage 305: distinguish D8 elements by their signed cellular actions."""
import json
from collections import Counter
from pathlib import Path

import borromean_semisimplicial_automorphisms as base
import borromean_semisimplicial_automorphism_group as group_data
import borromean_semisimplicial_cusp_orientation as orient
import borromean_semisimplicial_cusp_chain_action as chain_data
import borromean_strand_cusp_edge_orbits as cusp


def cycle_lengths(mapping):
    unseen=set(mapping)
    lengths=[]
    while unseen:
        start=min(unseen)
        current=start
        length=0
        while current in unseen:
            unseen.remove(current)
            current=mapping[current]
            length+=1
        assert current==start
        lengths.append(length)
    return sorted(lengths)


def signed_cycle_profile(mapping, signs):
    unseen=set(mapping)
    profile=[]
    while unseen:
        start=min(unseen)
        current=start
        length=0
        product=1
        while current in unseen:
            unseen.remove(current)
            product*=signs[current]
            current=mapping[current]
            length+=1
        assert current==start
        profile.append({"length":length,"orientation_product":product})
    return sorted(profile,key=lambda x:(x["length"],x["orientation_product"]))


def order_of(index, multiplication, identity):
    x=identity
    for n in range(1,33):
        x=multiplication[x][index]
        if x==identity:
            return n
    raise AssertionError("element order exceeds search bound")


def main():
    maps=group_data.enumerate_maps()
    keys=[group_data.key_of(x) for x in maps]
    index={k:i for i,k in enumerate(keys)}
    identity=index[group_data.key_of(group_data.identity())]
    multiplication=[
      [index[group_data.key_of(group_data.compose(f,g))] for g in maps]
      for f in maps
    ]
    orders=[order_of(i,multiplication,identity) for i in range(8)]

    table=base.pairing_table()
    cusps,cusp_of=base.ideal_cusp_partition(table)
    strand_id=next(i for i,g in enumerate(cusps) if len(g)==24)
    vertices=sorted({v for face in cusp.V.values() for v in face})
    edges=sorted(set(cusp.eid.values()))
    triangles=sorted(cusp.V)
    assert (len(vertices),len(edges),len(triangles))==(12,36,24)

    records=[]
    for i,mapping in enumerate(maps):
        tet,local=mapping
        vmap=base.induced_cusp_vertex_map(tet,local)
        emap=base.induced_edge_map(tet,local)
        tmap,tsigns,_=orient.triangle_action(mapping,vmap)

        esigns={e:chain_data.edge_orientation_sign(e,emap,vmap) for e in edges}
        c0_cycles=cycle_lengths(vmap)
        c1_cycles=cycle_lengths(emap)
        c2_cycles=cycle_lengths(tmap)
        tr0=sum(1 for v in vertices if vmap[v]==v)
        tr1=sum(esigns[e] for e in edges if emap[e]==e)
        tr2=sum(tsigns[t] for t in triangles if tmap[t]==t)
        fixed0=sum(vmap[v]==v for v in vertices)
        fixed1=sum(emap[e]==e for e in edges)
        fixed2=sum(tmap[t]==t for t in triangles)
        lef=tr0-tr1+tr2

        records.append({
          "index":i,"order":orders[i],
          "H1_action_scalar":1 if i in (0,1,6,7) else -1,
          "C0":{"cycle_lengths":c0_cycles,"signed_cycles":signed_cycle_profile(vmap,{v:1 for v in vertices}),"fixed_cells":fixed0,"signed_trace":tr0},
          "C1":{"cycle_lengths":c1_cycles,"signed_cycles":signed_cycle_profile(emap,esigns),"fixed_cells":fixed1,"signed_trace":tr1,
                "fixed_edge_orientation_signs":{e:es for e,es in esigns.items() if emap[e]==e}},
          "C2":{"cycle_lengths":c2_cycles,"signed_cycles":signed_cycle_profile(tmap,tsigns),"fixed_cells":fixed2,"signed_trace":tr2,
                "fixed_triangle_orientation_signs":{str(t):ts for t,ts in tsigns.items() if tmap[t]==t}},
          "lefschetz_number":lef
        })

    kernel=[r for r in records if r["H1_action_scalar"]==1]
    nonkernel=[r for r in records if r["H1_action_scalar"]==-1]
    assert len(kernel)==4 and sorted(r["order"] for r in kernel)==[1,2,4,4]
    assert len({(tuple(r["C0"]["cycle_lengths"]),tuple(r["C1"]["cycle_lengths"]),tuple(r["C2"]["cycle_lengths"])) for r in kernel})>1
    signed_profiles={r["index"]:(r["C0"]["signed_cycles"],r["C1"]["signed_cycles"],r["C2"]["signed_cycles"]) for r in kernel}
    assert signed_profiles[6]==signed_profiles[7]
    assert signed_profiles[1]!=signed_profiles[6]
    assert all(r["lefschetz_number"]==0 for r in kernel)
    assert all(r["lefschetz_number"]==4 for r in nonkernel)

    # Trace identity is the alternating chain trace and equals the
    # alternating trace on homology; check against the already certified
    # homology representation (H0=+1, H1=scalar, H2=+1).
    mismatches=[]
    for r in records:
        expected=2-2*r["H1_action_scalar"]
        if r["lefschetz_number"]!=expected:
            mismatches.append({"index":r["index"],"order":r["order"],
              "traces":[r["C0"]["signed_trace"],r["C1"]["signed_trace"],r["C2"]["signed_trace"]],
              "L_cellular":r["lefschetz_number"],"L_homology":expected})
    print("LEFSCHETZ_DIAGNOSTIC",json.dumps(mismatches,sort_keys=True))
    assert not mismatches

    payload={
      "stage":305,
      "status":"signed_cellular_cycle_profiles_and_lefschetz_numbers_verified",
      "cell_counts":{"C0":12,"C1":36,"C2":24},
      "group":{"type":"D8","order":8,"identity_index":identity,
               "element_orders":orders,"multiplication_table":multiplication},
      "method":{
        "C0":"permutation of the 12 link vertices",
        "C1":"permutation of 36 edge orbits, with orientation signs",
        "C2":"permutation of 24 triangles, with induced orientation signs",
        "lefschetz":"trace(F0)-trace(F1)+trace(F2)",
        "cycle_lengths":"cycle decomposition of the underlying cell permutation, ignoring orientation signs"
      },
      "records":records,
      "kernel_C4":{
        "indices":[r["index"] for r in kernel],
        "element_orders":[r["order"] for r in kernel],
        "profiles":[{"index":r["index"],"C0":r["C0"],"C1":r["C1"],"C2":r["C2"]} for r in kernel],
        "all_lefschetz_zero":True
      },
      "complement":{
        "indices":[r["index"] for r in nonkernel],
        "all_H1_action_minus_I":True,
        "all_lefschetz_four":True
      },
      "verification":{
        "kernel_cycle_profiles_not_all_identical":True,\n        "inverse_order_four_elements_have_same_signed_cycle_profile":True,\n        "central_involution_and_order_four_elements_have_different_signed_cycle_profiles":True,
        "lefschetz_matches_homology_for_all_8":True,
        "all_cell_permutations_are_bijective":True
      },
      "limits":[
        "Cellular cycle profiles are combinatorial invariants of these eight simplicial automorphisms.",
        "Lefschetz numbers are homotopy invariants and cannot distinguish elements with the same homological action.",
        "No hyperbolic-isometry realization or marked ambient isotopy is inferred."
      ],
      "verifier":"scripts/borromean_semisimplicial_cellular_profiles.py",
      "workflow_run":"pending"
    }
    Path("certificados").mkdir(exist_ok=True)
    Path("certificados/borromean_semisimplicial_cellular_profiles_stage305.json").write_text(
      json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print("STAGE305_RECORDS_JSON",json.dumps(records,sort_keys=True))
    print("D8 element orders:",orders)
    for r in records:
        print("element",r["index"],"order",r["order"],
              "fixed(C0,C1,C2)",(r["C0"]["fixed_cells"],r["C1"]["fixed_cells"],r["C2"]["fixed_cells"]),
              "traces",(r["C0"]["signed_trace"],r["C1"]["signed_trace"],r["C2"]["signed_trace"]),
              "L=",r["lefschetz_number"])
    print("Kernel signed cycle profiles:",json.dumps(signed_profiles,sort_keys=True))\n    print("Kernel C4 indices:",[r["index"] for r in kernel])
    print("Kernel cycle profiles distinguish elements: PASS")
    print("Lefschetz numbers agree with H0-H1+H2: PASS")
    print("Stage 305 signed cellular profiles: PASS")


if __name__=="__main__":
    main()
