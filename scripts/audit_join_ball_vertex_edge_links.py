"""Combinatorial vertex and edge link audit for the join P*C."""
from __future__ import annotations
from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from itertools import combinations

@dataclass(frozen=True)
class JoinBallLinksAudit:
    errors: tuple[str,...]
    vertex_links_checked: int
    vertex_sphere_links: int
    vertex_disk_links: int
    edge_links_checked: int
    edge_cycle_links: int
    edge_path_links: int
    @property
    def locally_manifold(self):
        return not self.errors

def _connected(vertices,edges):
    if not vertices: return False
    adj={v:set() for v in vertices}
    for a,b in edges: adj[a].add(b); adj[b].add(a)
    seen={next(iter(vertices))}; todo=list(seen)
    while todo:
        v=todo.pop()
        for w in adj[v]-seen: seen.add(w); todo.append(w)
    return seen==set(vertices)

def _cycle_graph(vertices,edges):
    if len(vertices)<3 or len(edges)!=len(vertices) or not _connected(vertices,edges): return False
    deg=Counter(v for e in edges for v in e)
    return all(deg[v]==2 for v in vertices)

def _path_graph(vertices,edges):
    if len(vertices)<2 or len(edges)!=len(vertices)-1 or not _connected(vertices,edges): return False
    deg=Counter(v for e in edges for v in e)
    return sum(deg[v]==1 for v in vertices)==2 and all(deg[v] in (1,2) for v in vertices)

def _surface_vertex_links_are_manifold(link_triangles,boundary_vertices):
    for v in {x for tri in link_triangles for x in tri}:
        lv=set(); le=set()
        for tri in link_triangles:
            if v in tri:
                rest=tuple(sorted(tri-{v}))
                lv.update(rest)
                if len(rest)==2: le.add(frozenset(rest))
        if v in boundary_vertices:
            if not _path_graph(lv,le): return False
        else:
            if not _cycle_graph(lv,le): return False
    return True
def audit_join_ball_vertex_edge_links(path_vertices,circle_vertices):
    errors=[]
    if len(path_vertices)!=6 or len(set(path_vertices))!=6:
        return JoinBallLinksAudit(("path must have six distinct vertices",),0,0,0,0,0,0)
    if len(circle_vertices)!=3 or len(set(circle_vertices))!=3 or set(path_vertices)&set(circle_vertices):
        return JoinBallLinksAudit(("circle must have three distinct vertices disjoint from path",),0,0,0,0,0,0)
    tets=[]
    for a,b in zip(path_vertices,path_vertices[1:]):
        for j in range(3): tets.append(frozenset((a,b,circle_vertices[j],circle_vertices[(j+1)%3])))
    vertex_spheres=vertex_disks=0
    for v in tuple(path_vertices)+tuple(circle_vertices):
        link_triangles=set()
        for tet in tets:
            if v in tet: link_triangles.add(frozenset(tet-{v}))
        link_vertices=set(); link_edges=set(); incidence=Counter()
        for tri in link_triangles:
            if len(tri)!=3: errors.append(f"vertex {v}: malformed triangle in link"); continue
            link_vertices.update(tri)
            for edge in combinations(sorted(tri),2):
                edge=frozenset(edge); link_edges.add(edge); incidence[edge]+=1
        if any(n>2 for n in incidence.values()): errors.append(f"vertex {v}: link edge has incidence greater than two")
        boundary_edges={e for e,n in incidence.items() if n==1}
        chi=len(link_vertices)-len(link_edges)+len(link_triangles)
        is_boundary_vertex=(v in (path_vertices[0],path_vertices[-1]) or v in circle_vertices)
        if not _connected(link_vertices,link_edges): errors.append(f"vertex {v}: link is disconnected")
        boundary_vertices={x for e in boundary_edges for x in e}
        if not _surface_vertex_links_are_manifold(link_triangles,boundary_vertices):
            errors.append(f"vertex {v}: link has a nonmanifold vertex link")
        if is_boundary_vertex:
            deg=Counter(x for e in boundary_edges for x in e)
            if chi!=1 or not boundary_edges or not _cycle_graph(boundary_vertices,boundary_edges):
                errors.append(f"vertex {v}: link is not a triangulated disk by Euler/boundary-cycle tests")
            else: vertex_disks+=1
        else:
            if chi!=2 or boundary_edges or any(n!=2 for n in incidence.values()):
                errors.append(f"vertex {v}: link is not a closed triangulated 2-sphere by incidence/Euler tests")
            else: vertex_spheres+=1
    edge_cycles=edge_paths=0
    edges=set()
    for tet in tets:
        edges.update(frozenset(e) for e in combinations(tet,2))
    for edge in edges:
        link_vertices=set(); link_edges=set()
        for tet in tets:
            if edge.issubset(tet):
                rest=tuple(sorted(tet-edge))
                link_vertices.update(rest)
                if len(rest)==2: link_edges.add(frozenset(rest))
        u,v=tuple(edge)
        if u in path_vertices and v in path_vertices:
            expected="cycle"; expected_vertices=3
        elif u in circle_vertices and v in circle_vertices:
            expected="path"; expected_vertices=6
        else:
            p=u if u in path_vertices else v
            expected="path" if p in (path_vertices[0],path_vertices[-1]) else "cycle"
            expected_vertices=3 if expected=="path" else 4
        if len(link_vertices)!=expected_vertices:
            errors.append(f"edge {tuple(sorted(edge))}: link has {len(link_vertices)} vertices, expected {expected_vertices}")
        good=_cycle_graph(link_vertices,link_edges) if expected=="cycle" else _path_graph(link_vertices,link_edges)
        if not good: errors.append(f"edge {tuple(sorted(edge))}: link is not the expected {expected}")
        elif expected=="cycle": edge_cycles+=1
        else: edge_paths+=1
    return JoinBallLinksAudit(tuple(errors),len(path_vertices)+len(circle_vertices),vertex_spheres,vertex_disks,len(edges),edge_cycles,edge_paths)