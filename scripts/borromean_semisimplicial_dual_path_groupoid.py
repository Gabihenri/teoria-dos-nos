#!/usr/bin/env python3
"""Stage 314: compare dual access paths as based words in the core pi_1 presentation.

Dual paths are lifted to edge paths in the barycentric semisimplicial
subdivision. Their difference is recorded as a word in the existing
spanning-tree generators. No nontriviality claim is made unless the word
is further reduced using the 2-simplex relators.
"""
from collections import defaultdict, deque
import json
from pathlib import Path

import borromean_semisimplicial_core as core
import borromean_strand_cusp_edge_orbits as cusp
import borromean_semisimplicial_dual_core_access_paths as dual

BASE_TET=0
TARGET_TRIANGLE=(3,1)
BLOCKED_EDGE=frozenset((0,3))


def alternate_dual_path(adjacency,start,target,blocked):
    parent={start:None}
    parent_edge={}
    queue=deque([start])
    while queue:
        u=queue.popleft()
        if u==target:
            break
        for v,edge in sorted(adjacency[u],key=lambda z:(z[0],z[1]["source_hexagon"])):
            if frozenset((u,v))==blocked:
                continue
            if v not in parent:
                parent[v]=u
                parent_edge[v]=edge
                queue.append(v)
    assert target in parent, "No alternate dual path avoiding selected edge"
    vertices=[]
    edges=[]
    v=target
    while v is not None:
        vertices.append(v)
        if parent[v] is not None:
            edges.append(parent_edge[v])
        v=parent[v]
    return list(reversed(vertices)),list(reversed(edges))


def local_cell_path(tetrahedra,face_edges,target_triangle):
    # Return ordered local occurrences of the barycentric edge path.
    # Across a paired hexagon, the source and target face occurrences are
    # distinct locally but represent the same quotient barycenter.
    steps=[]
    quotient_vertex_cells=[(tetrahedra[0],"P")]
    for edge in face_edges:
        source_poly=(edge["source_tetrahedron"],"P")
        source_hex=(edge["source_tetrahedron"],"H",edge["source_hexagon"])
        target_hex=(edge["target_tetrahedron"],"H",edge["target_hexagon"])
        target_poly=(edge["target_tetrahedron"],"P")
        steps.append((source_poly,source_hex))
        quotient_vertex_cells.append(source_hex)
        quotient_vertex_cells.append(target_poly)
        steps.append((target_hex,target_poly))
    last_poly=(tetrahedra[-1],"P")
    target_face=(target_triangle[0],"T",target_triangle[1])
    steps.append((last_poly,target_face))
    quotient_vertex_cells.append(target_face)
    return steps,quotient_vertex_cells

def cell_dimension(cell):
    return 3 if cell[1]=="P" else 2


def flag_edge_key(a,b):
    return (a,b) if cell_dimension(a)<cell_dimension(b) else (b,a)


def reduce_word(word):
    out=[]
    for letter in word:
        if out and out[-1][0]==letter[0] and out[-1][1]==-letter[1]:
            out.pop()
        else:
            out.append(letter)
    return out


def inverse_word(word):
    return [(name,-sign) for name,sign in reversed(word)]


def main():
    adjacency,paired=dual.build_dual_graph()
    direct_tets,direct_faces=dual.shortest_dual_path(adjacency,BASE_TET,TARGET_TRIANGLE[0])
    alt_tets,alt_faces=alternate_dual_path(
        adjacency,BASE_TET,TARGET_TRIANGLE[0],BLOCKED_EDGE
    )
    assert direct_tets[0]==alt_tets[0]==BASE_TET
    assert direct_tets[-1]==alt_tets[-1]==TARGET_TRIANGLE[0]
    assert direct_tets!=alt_tets

    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)

    vertices=sorted(
        (root for root,group in groups.items() if len(group[0])==1),
        key=repr
    )
    edges=sorted(
        (root for root,group in groups.items() if len(group[0])==2),
        key=repr
    )
    edge_data={}
    adjacency_1=defaultdict(list)
    for edge in edges:
        representative=groups[edge][0]
        source=root_of[(representative[0],)]
        target=root_of[(representative[1],)]
        for occurrence in groups[edge]:
            assert root_of[(occurrence[0],)]==source
            assert root_of[(occurrence[1],)]==target
        edge_data[edge]=(source,target)
        adjacency_1[source].append((target,edge))
        adjacency_1[target].append((source,edge))

    base_triangle=(3,1)
    labels=cusp.labels(base_triangle)
    global_vertices=cusp.V[base_triangle]
    local_label=labels[global_vertices.index(0)]
    basepoint=root_of[((base_triangle[0],"v",base_triangle[1],local_label),)]
    parent={basepoint:None}
    parent_edge={}
    queue=deque([basepoint])
    while queue:
        u=queue.popleft()
        for v,edge in sorted(adjacency_1[u],key=lambda z:(repr(z[0]),repr(z[1]))):
            if v not in parent:
                parent[v]=u
                parent_edge[v]=edge
                queue.append(v)
    assert set(parent)==set(vertices)
    tree_edges=set(parent_edge.values())
    non_tree=[e for e in edges if e not in tree_edges]
    generator={edge:f"g{i+1}" for i,edge in enumerate(non_tree)}

    def lifted_path_word(tetrahedra,face_edges):
        local_steps,local_vertices=local_cell_path(tetrahedra,face_edges,TARGET_TRIANGLE)
        quotient_vertices=[root_of[(cell,)] for cell in local_vertices]
        word=[]
        for i,(a,b) in enumerate(local_steps):
            e=root_of[flag_edge_key(a,b)]
            source,target=quotient_vertices[i:i+2]
            endpoints=edge_data[e]
            if e in tree_edges:
                continue
            if (source,target)==endpoints:
                word.append((generator[e],1))
            elif (source,target)==(endpoints[1],endpoints[0]):
                word.append((generator[e],-1))
            else:
                raise AssertionError(("edge orientation mismatch",a,b,source,target,endpoints))
        return reduce_word(word),[repr(v) for v in quotient_vertices],len(local_steps)

    for edge in direct_faces+alt_faces:
        source_hex=(edge["source_tetrahedron"],"H",edge["source_hexagon"])
        target_hex=(edge["target_tetrahedron"],"H",edge["target_hexagon"])
        assert root_of[(source_hex,)]==root_of[(target_hex,)], ("paired face barycenters not identified",edge)
    direct_word,direct_vertices,direct_edge_count=lifted_path_word(direct_tets,direct_faces)
    alternate_word,alternate_vertices,alternate_edge_count=lifted_path_word(alt_tets,alt_faces)
    difference=reduce_word(direct_word+inverse_word(alternate_word))

    payload={
      "stage":314,
      "status":"two_dual_access_paths_lifted_to_based_pi1_words",
      "basepoint":{
        "description":"same strand-cusp link vertex 0 used by the semisimplicial pi1 spanning-tree presentation",
        "triangle":[3,1]
      },
      "target_boundary_triangle":[TARGET_TRIANGLE[0],TARGET_TRIANGLE[1]],
      "dual_paths":{
        "direct":{
          "tetrahedra":direct_tets,
          "crossed_hexagons":[[e["source_tetrahedron"],e["source_hexagon"],e["target_tetrahedron"],e["target_hexagon"]] for e in direct_faces],
          "barycentric_vertices":direct_vertices,
          "barycentric_edge_count":direct_edge_count,
          "collapsed_spanning_tree_word":direct_word
        },
        "alternate":{
          "tetrahedra":alt_tets,
          "crossed_hexagons":[[e["source_tetrahedron"],e["source_hexagon"],e["target_tetrahedron"],e["target_hexagon"]] for e in alt_faces],
          "barycentric_vertices":alternate_vertices,
          "barycentric_edge_count":alternate_edge_count,
          "collapsed_spanning_tree_word":alternate_word
        }
      },
      "difference_loop":{
        "based_at":"abstract barycenter of truncated tetrahedron 0, with basepoint transport represented through the pi1 spanning tree rooted at cusp-link vertex 0",
        "word_convention":"direct path followed by inverse of alternate path",
        "reduced_word":difference,
        "length":len(difference),
        "nontriviality_status":"NOT_DECIDED_BY_FREE_REDUCTION",
        "reason":"A nonempty reduced word in the free generators can still be trivial after imposing the 2-simplex relators."
      },
      "pi1_presentation":{
        "basepoint_vertex":repr(basepoint),
        "tree_edges":len(tree_edges),
        "generators":len(non_tree),
        "relators":sum(1 for root,group in groups.items() if len(group[0])==3)
      },
      "conclusions":{
        "two_distinct_cellular_access_paths_constructed":True,
        "both_paths_end_at_same_boundary_triangle":True,
        "path_difference_word_computed_in_spanning_tree_generators":True,
        "word_nontriviality_in_pi1_proved":False,
        "meilhan_diagram_basepoint_identified":False,
        "wirtinger_meridian_identification_certified":False
      },
      "verifier":"scripts/borromean_semisimplicial_dual_path_groupoid.py",
      "workflow_run":"pending"
    }
    out=Path("certificados/borromean_semisimplicial_dual_path_groupoid_stage314.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print("Direct dual path:",direct_tets)
    print("Alternate dual path:",alt_tets)
    print("Both terminate at boundary triangle:",TARGET_TRIANGLE)
    print("Barycentric path edge counts:",direct_edge_count,alternate_edge_count)
    print("Direct collapsed word:",direct_word)
    print("Alternate collapsed word:",alternate_word)
    print("Direct collapsed word length:",len(direct_word))
    print("Alternate collapsed word length:",len(alternate_word))
    print("Difference loop reduced word:",difference)
    print("Difference-loop triviality in pi1: NOT DECIDED BY FREE REDUCTION")
    print("Stage 314 dual path groupoid comparison: PASS")


if __name__=="__main__":
    main()
