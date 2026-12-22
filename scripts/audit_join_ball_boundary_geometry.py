"""Exact geometric audit of the six boundary triangles of a join-ball model."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate, audit_join_ball_geometric_anchors
from scripts.audit_join_ball_boundary_surface import _audit as _audit_surface
from scripts.audit_tetrahedron_exact_barycentric_intersection import _solve_square, exact_point_in_simplex
from scripts.verify_join_ball_tetrahedra import _sub

def _cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

@dataclass(frozen=True)
class BoundaryGeometrySideAudit:
    triangles_checked: int
    degenerate_triangles: tuple[tuple[int,int,int],...]
    pair_intersection_errors: tuple[tuple[tuple[int,int,int],tuple[int,int,int],str],...]
    @property
    def certified_embedded_boundary(self):
        return not self.degenerate_triangles and not self.pair_intersection_errors

@dataclass(frozen=True)
class JoinBallBoundaryGeometryAudit:
    errors: tuple[str,...]
    source: BoundaryGeometrySideAudit
    target: BoundaryGeometrySideAudit
    @property
    def both_boundaries_embedded(self):
        return not self.errors and self.source.certified_embedded_boundary and self.target.certified_embedded_boundary

def _intersection_vertices(left,right):
    cols=[(Fraction(p[0]),Fraction(p[1]),Fraction(p[2]),Fraction(1),Fraction(0)) for p in left]
    cols += [(-Fraction(q[0]),-Fraction(q[1]),-Fraction(q[2]),Fraction(0),Fraction(1)) for q in right]
    rhs=(Fraction(0),Fraction(0),Fraction(0),Fraction(1),Fraction(1))
    points=set()
    for basis in combinations(range(6),5):
        matrix=[[cols[j][i] for j in basis] for i in range(5)]
        sol=_solve_square(matrix,rhs)
        if sol is None or any(x<0 for x in sol): continue
        weights=[Fraction(0)]*6
        for j,x in zip(basis,sol): weights[j]=x
        lam=weights[:3]; mu=weights[3:]
        if sum(lam)!=1 or sum(mu)!=1: continue
        p=tuple(sum(lam[i]*left[i][k] for i in range(3)) for k in range(3))
        q=tuple(sum(mu[i]*right[i][k] for i in range(3)) for k in range(3))
        if p==q: points.add(p)
    return tuple(sorted(points))

def _audit(path,circle,path_points,circle_points):
    topo=_audit_surface(path,circle)
    labels={path[0]:path_points[0],path[-1]:path_points[-1]}
    labels.update(dict(zip(circle,circle_points)))
    triangles=topo.triangles
    degenerate=[]
    for tri in triangles:
        a,b,c=(labels[v] for v in tri)
        if _cross(_sub(b,a),_sub(c,a))==(0,0,0): degenerate.append(tri)
    errors=[]
    for left,right in combinations(triangles,2):
        shared=tuple(sorted(set(left)&set(right)))
        points=_intersection_vertices([labels[v] for v in left],[labels[v] for v in right])
        if not shared:
            if points:
                errors.append((left,right,"geometric intersection exists for combinatorially disjoint triangles"))
            continue
        if not points:
            errors.append((left,right,"expected shared simplex is absent from geometric intersection"))
            continue
        simplex=[labels[v] for v in shared]
        if any(exact_point_in_simplex(p,simplex) is None for p in points):
            errors.append((left,right,"geometric intersection exceeds the shared simplex"))
    return BoundaryGeometrySideAudit(len(triangles),tuple(degenerate),tuple(errors))

def audit_join_ball_boundary_geometry(cert: JoinBallGeometricAnchorCertificate):
    anchors=audit_join_ball_geometric_anchors(cert)
    empty=BoundaryGeometrySideAudit(0,(),())
    if not anchors.certified_anchor_compatibility:
        return JoinBallBoundaryGeometryAudit(("invalid geometric anchor certificate",),empty,empty)
    c=cert.combinatorial
    return JoinBallBoundaryGeometryAudit((),
        _audit(c.source_path,c.circle_vertices,cert.source_path_points,cert.circle_points),
        _audit(c.target_path,c.circle_vertices,cert.target_path_points,cert.circle_points))