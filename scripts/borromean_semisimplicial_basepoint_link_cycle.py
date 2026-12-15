#!/usr/bin/env python3
"""Stage 310: compute the link cycle and local rotation induced at cusp vertex 0."""
import json
from pathlib import Path
import borromean_semisimplicial_automorphisms as base
import borromean_semisimplicial_automorphism_group as group_data
import borromean_semisimplicial_cusp_orientation as orient
import borromean_strand_cusp_edge_orbits as cusp

V0=0
R_INDEX=6
S_INDEX=2


def incident_edge_for_corner(triangle, corner):
    vertices=cusp.V[triangle]
    position=vertices.index(corner)
    opposite=[w for i,w in enumerate(cusp.labels(triangle)) if i!=position]
    assert len(opposite)==2
    # The edge from the base vertex to the other endpoint is opposite the other non-base corner.
    other=next(v for v in vertices if v!=corner)
    other_position=vertices.index(other)
    side=cusp.labels(triangle)[other_position]
    return cusp.eid[(triangle,side)]


def main():
    maps=group_data.enumerate_maps()
    assert len(maps)==8
    incident_triangles=sorted(t for t,vs in cusp.V.items() if V0 in vs)
    link_edges=[]
    for t in incident_triangles:
        others=[v for v in cusp.V[t] if v!=V0]
        assert len(others)==2
        e1=incident_edge_for_corner(t,V0)
        # Get the two edges at V0 by selecting each endpoint in the triangle.
        at_vertex=[]
        for w in others:
            position=cusp.V[t].index(w)
            side=cusp.labels(t)[position]
            at_vertex.append(cusp.eid[(t,side)])
        assert len(set(at_vertex))==2
        link_edges.append({"triangle":list(t),"link_edge":sorted(at_vertex)})
    link_vertices=sorted({e for row in link_edges for e in row["link_edge"]})
    assert len(link_vertices)==6 and len(link_edges)==6
    adjacency={e:set() for e in link_vertices}
    for row in link_edges:
        a,b=row["link_edge"]
        adjacency[a].add(b); adjacency[b].add(a)
    assert all(len(adjacency[e])==2 for e in link_vertices)
    # Deterministic cyclic ordering, beginning at lexicographically smallest edge.
    start=link_vertices[0]
    cycle=[start]
    prev=None; current=start
    while True:
        nxt=sorted(adjacency[current]-({prev} if prev is not None else set()))[0]
        if nxt==start:
            break
        assert nxt not in cycle
        cycle.append(nxt)
        prev,current=current,nxt
    assert len(cycle)==6 and set(cycle)==set(link_vertices)
    # Build all induced edge actions and triangle actions.
    actions=[]
    for mapping in maps:
        tet,local=mapping
        vm=base.induced_cusp_vertex_map(tet,local)
        em=base.induced_edge_map(tet,local)
        tm,ts,_=orient.triangle_action(mapping,vm)
        actions.append({"v":vm,"e":em,"t":tm,"ts":ts})
    records=[]
    for i,a in enumerate(actions):
        fixes=a["v"][V0]==V0
        perm=[cycle.index(a["e"][e]) for e in cycle] if fixes else None
        # A simplicial automorphism of the link cycle is a dihedral permutation.
        shifts=[k for k in range(6) if perm==[(j+k)%6 for j in range(6)]] if fixes else []
        reversals=[k for k in range(6) if perm==[(k-j)%6 for j in range(6)]] if fixes else []
        records.append({
          "group_index":i,
          "fixes_basepoint":fixes,
          "link_edge_permutation_indices":perm,
          "cyclic_shift":shifts[0] if shifts else None,
          "is_link_reflection":bool(reversals),
          "orientation_degree_on_surface":sorted(set(a["ts"].values()))[0]
        })
    stabilizer=[r for r in records if r["fixes_basepoint"]]
    assert len(stabilizer)==2
    identity=next(r for r in stabilizer if r["group_index"]==0)
    residual=next(r for r in stabilizer if r["group_index"]==3)
    assert identity["link_edge_permutation_indices"]==list(range(6))
    assert residual["cyclic_shift"]==3 and not residual["is_link_reflection"]
    assert residual["orientation_degree_on_surface"]==1
    # A directed edge germ is fixed only by the identity.
    directed_germ_stabilizers={}
    for edge in cycle:
        directed_germ_stabilizers[edge]=[
          r["group_index"] for r in stabilizer
          if actions[r["group_index"]]["e"][edge]==edge
        ]
        assert directed_germ_stabilizers[edge]==[0]
    payload={
      "stage":310,"status":"cusp_vertex_link_cycle_action_certified",
      "basepoint":V0,
      "link":{"type":"C6","vertices_are_incident_edge_germs":cycle,
              "edges_are_incident_cusp_triangles":link_edges,
              "vertex_degree":2,"cycle_length":6},
      "basepoint_stabilizer_indices":[r["group_index"] for r in stabilizer],
      "actions_on_link":records,
      "residual_element":{
        "group_index":3,"link_action":"half-turn (shift by 3 on C6)",
        "preserves_cyclic_order":True,"reverses_link_order":False,
        "surface_orientation_degree":1,
        "fixed_link_vertices":[],
        "directed_edge_germ_stabilizers":directed_germ_stabilizers
      },
      "conclusions":{
        "residual_point_stabilizer_acts_as_order_two_rotation_on_link":True,
        "one_distinguished_incident_edge_germ_breaks_residual_symmetry":True,
        "no_local_reflection_obstruction":True,
        "local_germ_is_not_a_complement_path_or_wirtinger_marking":True
      },
      "limits":[
        "The link cycle is computed from the triangulated cusp surface and its simplicial face incidences.",
        "The residual symmetry is an element of the finite combinatorial D8 action; no ambient or hyperbolic realization is asserted.",
        "A directed edge germ in the cusp is not by itself a path in the link complement.",
        "No identification of the cusp or its cycles with m1, m2, or m3 is inferred."
      ],
      "verifier":"scripts/borromean_semisimplicial_basepoint_link_cycle.py",
      "workflow_run":"pending"
    }
    Path("certificados").mkdir(exist_ok=True)
    Path("certificados/borromean_semisimplicial_basepoint_link_cycle_stage310.json").write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print("Basepoint link cycle:",cycle)
    print("Basepoint stabilizer:",[r["group_index"] for r in stabilizer])
    print("Residual index 3 link permutation:",residual["link_edge_permutation_indices"])
    print("Residual action is half-turn preserving cyclic order: PASS")
    print("Every distinguished edge germ has trivial stabilizer: PASS")
    print("Stage 310 cusp basepoint link cycle: PASS")


if __name__=="__main__":
    main()
