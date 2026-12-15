#!/usr/bin/env python3
"""Stage 425: decompose the semisimplicial boundary into its cusp components.

Uses the actual barycentric flag quotient of the compact core. It identifies
boundary 0-simplices, connects them through boundary 1-simplices, and assigns
each boundary simplex to its connected component. It does not yet compute the
induced H1 inclusion map.
"""
from collections import Counter, defaultdict
import json
from pathlib import Path
import borromean_semisimplicial_core as core

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"certificados/borromean_stage425_boundary_cusp_components.json"

class DSU:
    def __init__(self,items): self.p={x:x for x in items}
    def find(self,x):
        if self.p[x]!=x:self.p[x]=self.find(self.p[x])
        return self.p[x]
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a!=b:self.p[b]=a

def lies_in_boundary_triangle(cell,tet,u):
    if cell[0]!=tet:return False
    kind=cell[1]
    if kind=="v":return cell[2]==u
    if kind=="s":return cell[2]==u
    if kind=="T":return cell[2]==u
    return False

def main():
    cells,closure=core.build_local_face_posets()
    flags=core.all_local_flags(cells,closure)
    groups,root_of=core.quotient_flags(flags)
    simplices,boundaries=core.boundary_matrices(groups,root_of)
    boundary_roots=set()
    for root,group in groups.items():
        flag=group[0]; tet=flag[0][0]
        if any(all(lies_in_boundary_triangle(cell,tet,u) for cell in flag) for u in range(4)):
            boundary_roots.add(root)
    assert len(boundary_roots)==576
    boundary_vertices=[r for r in boundary_roots if len(groups[r][0])==1]
    boundary_edges=[r for r in boundary_roots if len(groups[r][0])==2]
    boundary_faces=[r for r in boundary_roots if len(groups[r][0])==3]
    assert (len(boundary_vertices),len(boundary_edges),len(boundary_faces))==(96,288,192)

    dsu=DSU(boundary_vertices)
    for e in boundary_edges:
        flag=groups[e][0]
        ends=[root_of[flag[:i]+flag[i+1:]] for i in range(2)]
        assert all(v in dsu.p for v in ends)
        dsu.union(*ends)
    comps=defaultdict(set)
    for v in boundary_vertices:comps[dsu.find(v)].add(v)
    ordered=sorted(comps.values(),key=lambda s:min(s))
    assert len(ordered)==3, [len(c) for c in ordered]
    vertex_component={v:i+1 for i,c in enumerate(ordered) for v in c}
    edge_component={}
    for e in boundary_edges:
        flag=groups[e][0]
        ends=[root_of[flag[:i]+flag[i+1:]] for i in range(2)]
        labels={vertex_component[x] for x in ends}
        assert len(labels)==1
        edge_component[e]=next(iter(labels))
    records=[]
    for cid,verts in enumerate(ordered,1):
        counts={0:len(verts),1:0,2:0}
        for e in boundary_edges:
            flag=groups[e][0]
            ends=[root_of[flag[:i]+flag[i+1:]] for i in range(2)]
            labels={vertex_component[x] for x in ends}
            assert len(labels)==1
            if edge_component[e]==cid:counts[1]+=1
        for f in boundary_faces:
            flag=groups[f][0]
            vfaces=[root_of[flag[:i]+flag[i+1:]] for i in range(3)]
            labels={edge_component[x] for x in vfaces}
            assert len(labels)==1
            if next(iter(labels))==cid:counts[2]+=1
        chi=counts[0]-counts[1]+counts[2]
        assert chi==0,(cid,counts,chi)
        records.append({"boundary_component":cid,"cells":{"vertices":counts[0],"edges":counts[1],"faces":counts[2]},"euler_characteristic":chi,"connected":True})
    payload={
      "stage":425,
      "status":"three_connected_boundary_cusp_components_certified",
      "source":"scripts/borromean_semisimplicial_core.py",
      "method":"Build the 3496 local barycentric flags, quotient across paired hexagons, extract the 2-dimensional boundary subcomplex, and compute connected components of its 1-skeleton.",
      "total_boundary_cells":{"vertices":96,"edges":288,"faces":192},
      "components":records,
      "checks":{"boundary_subcomplex_counts_match_core":True,"exactly_three_components":True,"every_boundary_edge_has_endpoints_in_one_component":True,"every_boundary_face_has_vertices_in_one_component":True,"each_component_euler_zero":True},
      "interpretation":"The compact-core model has exactly three connected boundary components; their cell counts need not be equal. Each has Euler characteristic zero. Stage 426 additionally verifies Betti numbers (1,2,1) over three finite fields for each component.",
      "limitations":["This stage does not identify which boundary component corresponds to cusp-link labels 1, 2, and 3 in the separate link reconstruction.","No explicit simplicial chain map from a chosen triangulation of each cusp link to this boundary subcomplex is recorded.","No induced H1 inclusion matrix, kernel, meridian, longitude, or based peripheral path is computed.","Euler characteristic zero alone does not prove each component is a torus; the separate Stage 422 orientable genus-one link certificates supply that classification."],
      "verifier":"scripts/borromean_stage425_boundary_cusp_components.py"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    for x in records:print("Boundary component",x["boundary_component"],x["cells"],"chi=",x["euler_characteristic"],"— PASS")
    print("Three connected boundary components — PASS")
    print("Stage 425: PASS")

if __name__=="__main__":main()

# Deterministic stage marker: boundary components are computed from the quotient flags.
