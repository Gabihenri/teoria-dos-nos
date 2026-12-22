"""Combinatorial audit of the prescribed boundary surface of a join 3-ball."""
from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate, audit_join_ball_map, _boundary_triangles

@dataclass(frozen=True)
class BoundarySurfaceAudit:
    vertices: tuple[int,...]
    edges: tuple[tuple[int,int],...]
    triangles: tuple[tuple[int,int,int],...]
    edge_incidence_errors: tuple[tuple[int,int],...]
    disconnected_components: tuple[tuple[int,...],...]
    bad_vertex_links: tuple[int,...]
    euler_characteristic: int
    @property
    def closed(self):
        return not self.edge_incidence_errors
    @property
    def connected(self):
        return len(self.disconnected_components)==1
    @property
    def vertex_links_are_cycles(self):
        return not self.bad_vertex_links
    @property
    def combinatorial_sphere_conditions(self):
        return self.closed and self.connected and self.vertex_links_are_cycles and self.euler_characteristic==2

@dataclass(frozen=True)
class JoinBallBoundaryAudit:
    errors: tuple[str,...]
    source: BoundarySurfaceAudit
    target: BoundarySurfaceAudit
    @property
    def both_satisfy_combinatorial_sphere_conditions(self):
        return not self.errors and self.source.combinatorial_sphere_conditions and self.target.combinatorial_sphere_conditions

def _components(vertices,edges):
    graph={v:set() for v in vertices}
    for a,b in edges: graph[a].add(b); graph[b].add(a)
    unseen=set(vertices); comps=[]
    while unseen:
        root=unseen.pop(); stack=[root]; comp={root}
        while stack:
            v=stack.pop()
            for w in graph[v]&unseen:
                unseen.remove(w); comp.add(w); stack.append(w)
        comps.append(tuple(sorted(comp)))
    return tuple(sorted(comps))

def _audit(path,circle):
    triangles=tuple(sorted(tuple(sorted(t)) for t in _boundary_triangles(path,circle)))
    vertices=tuple(sorted(set(path[0:1]+path[-1:]+circle)))
    edge_counts={}
    for tri in triangles:
        for edge in combinations(tri,2):
            edge_counts[tuple(sorted(edge))]=edge_counts.get(tuple(sorted(edge)),0)+1
    edges=tuple(sorted(edge_counts))
    bad_edges=tuple(e for e,n in edge_counts.items() if n!=2)
    comps=_components(vertices,edges)
    bad_links=[]
    for v in vertices:
        link_edges=[]
        link_vertices=set()
        for tri in triangles:
            if v in tri:
                other=tuple(x for x in tri if x!=v)
                link_edges.append(tuple(sorted(other))); link_vertices.update(other)
        degree={x:0 for x in link_vertices}
        for a,b in link_edges: degree[a]+=1; degree[b]+=1
        link_comps=_components(tuple(sorted(link_vertices)),tuple(link_edges)) if link_vertices else ()
        if not link_edges or any(d!=2 for d in degree.values()) or len(link_comps)!=1:
            bad_links.append(v)
    chi=len(vertices)-len(edges)+len(triangles)
    return BoundarySurfaceAudit(vertices,edges,triangles,bad_edges,comps,tuple(bad_links),chi)

def audit_join_ball_boundary_surface(cert: JoinBallMapCertificate):
    base=audit_join_ball_map(cert)
    empty=BoundarySurfaceAudit((),(),(),(),(),(),0)
    if not base.certified_combinatorial_pl_homeomorphism:
        return JoinBallBoundaryAudit(("invalid combinatorial join-ball certificate",),empty,empty)
    return JoinBallBoundaryAudit((),_audit(cert.source_path,cert.circle_vertices),_audit(cert.target_path,cert.circle_vertices))