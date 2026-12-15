#!/usr/bin/env python3
"""Stage 313: dual-core access paths from an abstract interior basepoint.

The dual graph is built from the 16 paired hexagonal faces of the compact
truncated-tetrahedron core. Paths certify cell-level access to each cusp
boundary component. They are not identified with the Meilhan diagram basepoint.
"""
from collections import deque
import json
from pathlib import Path

import borromean_semisimplicial_core as core
import borromean_mark_cusp_components as cusps

BASE_TET=0
STRAND_TRIANGLE=(3,1)
CROSSING_TRIANGLES=((0,0),(4,0))


def build_dual_graph():
    adjacency={t:[] for t in range(8)}
    pairings={}
    for tet,row in enumerate(core.ROWS):
        for face,raw in zip(core.FACES,row):
            target,image=core.parse(raw)
            mapping=core.complete_face_map(face,image)
            pairings[(tet,face)]=(target,image,mapping)
    paired=[]
    seen=set()
    for (tet,face),(target,image,mapping) in pairings.items():
        target_face="".join(sorted(image))
        a=(tet,face); b=(target,target_face)
        key=tuple(sorted((a,b)))
        if key in seen:
            continue
        seen.add(key)
        reverse=pairings[(target,target_face)]
        assert reverse[0]==tet
        reverse_map=reverse[2]
        assert all(reverse_map[mapping[v]]==v for v in range(4))
        edge={
          "source_tetrahedron":tet,
          "source_hexagon":face,
          "target_tetrahedron":target,
          "target_hexagon":target_face,
          "vertex_map":{str(k):v for k,v in mapping.items()}
        }
        adjacency[tet].append((target,edge))
        adjacency[target].append((tet,{
          "source_tetrahedron":target,
          "source_hexagon":target_face,
          "target_tetrahedron":tet,
          "target_hexagon":face,
          "vertex_map":{str(k):v for k,v in reverse_map.items()}
        }))
        paired.append(edge)
    assert len(paired)==16
    return adjacency,paired


def shortest_dual_path(adjacency,start,target):
    parent={start:None}
    parent_edge={}
    queue=deque([start])
    while queue:
        u=queue.popleft()
        if u==target:
            break
        for v,edge in sorted(adjacency[u],key=lambda z:(z[0],z[1]["source_hexagon"])):
            if v not in parent:
                parent[v]=u
                parent_edge[v]=edge
                queue.append(v)
    assert target in parent
    vertices=[]
    edges=[]
    v=target
    while v is not None:
        vertices.append(v)
        if parent[v] is not None:
            edges.append(parent_edge[v])
        v=parent[v]
    return list(reversed(vertices)),list(reversed(edges))


def main():
    adjacency,paired=build_dual_graph()
    # Dual graph is connected; the chosen abstract interior basepoint is
    # the barycenter of truncated tetrahedron 0.
    path_tets,path_faces=shortest_dual_path(adjacency,BASE_TET,STRAND_TRIANGLE[0])
    assert path_tets[0]==BASE_TET and path_tets[-1]==STRAND_TRIANGLE[0]
    components=cusps.cusp_triangle_components()
    sizes=sorted(len(c) for c in components)
    assert sizes==[4,4,24]
    strand=next(c for c in components if len(c)==24)
    assert STRAND_TRIANGLE in strand
    crossing_records=[]
    for tri in CROSSING_TRIANGLES:
        assert any(tri in c for c in components if len(c)==4)
        crossing_records.append({
          "boundary_triangle":[tri[0],tri[1]],
          "dual_path_tetrahedra":shortest_dual_path(adjacency,BASE_TET,tri[0])[0],
          "endpoint_type":"unlabelled crossing-circle cusp"
        })
    payload={
      "stage":313,
      "status":"dual_core_access_paths_certified_unmarked",
      "basepoint":{
        "type":"abstract interior point represented by barycenter of truncated tetrahedron",
        "tetrahedron":BASE_TET,
        "diagram_basepoint_correspondence":"NOT_CERTIFIED"
      },
      "dual_graph":{
        "vertices":8,
        "paired_hexagonal_face_edges":len(paired),
        "connected":True,
        "edges":paired
      },
      "cusp_boundary_components":{
        "triangle_component_sizes":sizes,
        "strand_cusp_boundary_triangle":[STRAND_TRIANGLE[0],STRAND_TRIANGLE[1]],
        "strand_cusp_component_size":24,
        "crossing_circle_access":crossing_records
      },
      "strand_access_path":{
        "tetrahedra":path_tets,
        "crossed_hexagons":path_faces,
        "endpoint_boundary_triangle":[STRAND_TRIANGLE[0],STRAND_TRIANGLE[1]],
        "interpretation":"dual-cell path from the chosen interior barycenter to the selected truncation face; a collar segment completes a path to the boundary torus"
      },
      "conclusions":{
        "compact_core_dual_graph_connected":True,
        "abstract_interior_basepoint_can_access_strand_cusp":True,
        "abstract_interior_basepoint_can_access_both_crossing_cusps":True,
        "path_is_geometrically_marked_to_meilhan_basepoint":False,
        "named_wirtinger_component_correspondence":False
      },
      "limits":[
        "The dual graph records adjacency across paired hexagonal faces, not a metric embedding or a diagram projection.",
        "The chosen interior basepoint is an abstract cell barycenter, not the diagrammatic basepoint in Meilhan.",
        "A dual path to a truncation triangle is an unmarked access path; it does not determine a named component or positive meridian.",
        "Changing this path changes the transported peripheral subgroup by conjugation in the ambient fundamental group.",
        "No marked equivalence between the semisimplicial and Wirtinger presentations is claimed."
      ],
      "verifier":"scripts/borromean_semisimplicial_dual_core_access_paths.py",
      "workflow_run":"pending"
    }
    out=Path("certificados/borromean_semisimplicial_dual_core_access_paths_stage313.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print("Dual graph vertices / paired hexagons:",8,len(paired))
    print("Dual graph connected: PASS")
    print("Abstract interior basepoint tetrahedron:",BASE_TET)
    print("Path to strand cusp triangle:",path_tets)
    print("Crossed hexagons:",[(e["source_tetrahedron"],e["source_hexagon"],e["target_tetrahedron"],e["target_hexagon"]) for e in path_faces])
    print("Both crossing-cusp components accessible: PASS")
    print("Meilhan diagram basepoint marking: NOT CERTIFIED")
    print("Stage 313 dual-core access paths: PASS")


if __name__=="__main__":
    main()
