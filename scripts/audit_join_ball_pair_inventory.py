"""Complete pair inventory with independently checkable exact certificates."""
from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations
from fractions import Fraction
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate, audit_join_ball_geometric_anchors
from scripts.audit_join_tetrahedron_lower_dimensional_pairs import _separator_normal, _disjoint_sat, _subv, _dot, _face_normals, _edges, _cross
from scripts.verify_join_ball_tetrahedra import _sub, _det, audit_join_ball_tetrahedra
from scripts.audit_tetrahedron_exact_barycentric_intersection import exact_tetrahedron_intersection

@dataclass(frozen=True)
class PairRecord:
    left: tuple[int,int,int,int]
    right: tuple[int,int,int,int]
    shared: tuple[int,...]
    kind: str
    certified: bool
    normal: tuple[Fraction,Fraction,Fraction] | None = None
    reason: str = ""
    intersection_status: str = "not-computed"
    witness: tuple[Fraction,Fraction,Fraction] | None = None

@dataclass(frozen=True)
class ComplexPairInventory:
    records: tuple[PairRecord,...]
    @property
    def counts(self):
        return {kind: sum(r.kind==kind for r in self.records) for kind in ("face","edge","vertex","disjoint")}
    @property
    def certified_counts(self):
        return {kind: sum(r.kind==kind and r.certified for r in self.records) for kind in ("face","edge","vertex","disjoint")}
    @property
    def unresolved(self):
        return tuple(r for r in self.records if not r.certified)

@dataclass(frozen=True)
class JoinBallPairInventory:
    errors: tuple[str,...]
    source: ComplexPairInventory
    target: ComplexPairInventory
    source_nondegenerate: bool
    target_nondegenerate: bool
    @property
    def all_pairs_certified(self):
        return not self.errors and not self.source.unresolved and not self.target.unresolved and self.source_nondegenerate and self.target_nondegenerate

def _build(path,circle,path_points,circle_points):
    points=dict(zip(path,path_points)); points.update(zip(circle,circle_points))
    tets=tuple((a,b,circle[j],circle[(j+1)%3]) for a,b in zip(path,path[1:]) for j in range(3))
    return tets,points

def _face_pair(left,right,shared,points):
    a,b,c=(points[v] for v in shared)
    dl=next(v for v in left if v not in shared); dr=next(v for v in right if v not in shared)
    sl=_det(_sub(points[dl],a),_sub(b,a),_sub(c,a))
    sr=_det(_sub(points[dr],a),_sub(b,a),_sub(c,a))
    return sl*sr<0


def _sat_axis_margins(left,right,points):
    A=[points[v] for v in left]; B=[points[v] for v in right]
    axes=_face_normals(left,points)+_face_normals(right,points)
    for a,b in _edges(left):
        u=_subv(points[b],points[a])
        for c,d in _edges(right):
            v=_subv(points[d],points[c])
            n=_cross(u,v)
            if n!=(0,0,0): axes.append(n)
    margins=[]
    for axis in axes:
        pa=[_dot(p,axis) for p in A]; pb=[_dot(p,axis) for p in B]
        margins.append(max(min(pb)-max(pa),min(pa)-max(pb)))
    return tuple(margins)

def _inventory(tets,points):
    records=[]
    for left,right in combinations(tets,2):
        shared=tuple(v for v in left if v in right)
        if len(shared)==3:
            ok=_face_pair(left,right,shared,points)
            records.append(PairRecord(left,right,shared,"face",ok,None,"opposite sides of shared face" if ok else "face-side test inconclusive or same-side"))
        elif len(shared) in (1,2):
            normal=_separator_normal(left,right,shared,points)
            kind="edge" if len(shared)==2 else "vertex"
            if normal is None:
                records.append(PairRecord(left,right,shared,kind,False,None,"no strict rational separator found"))
            else:
                base=points[shared[0]]
                lv=[_dot(normal,_subv(points[v],base)) for v in left if v not in shared]
                rv=[_dot(normal,_subv(points[v],base)) for v in right if v not in shared]
                orthogonal=(len(shared)!=2 or _dot(normal,_subv(points[shared[1]],base))==0)
                ok=orthogonal and (all(x>0 for x in lv) and all(x<0 for x in rv) or all(x<0 for x in lv) and all(x>0 for x in rv))
                records.append(PairRecord(left,right,shared,kind,ok,normal,"normal independently satisfies strict inequalities" if ok else "reconstructed normal failed direct verification"))
        elif len(shared)==0:
            margins=_sat_axis_margins(left,right,points)
            ok=any(gap>0 for gap in margins)
            if ok:
                reason="strict SAT separation certified"
            else:
                zero=sum(gap==0 for gap in margins)
                overlap=sum(gap<0 for gap in margins)
                reason=f"no strict separator: {zero} zero-margin axes, {overlap} overlapping axes; SAT does not certify disjointness"
            exact=exact_tetrahedron_intersection([points[v] for v in left],[points[v] for v in right])
            status="intersecting" if exact.intersects else "disjoint"
            if exact.intersects and not ok:
                reason += "; exact barycentric witness proves intersection"
            elif not exact.intersects and not ok:
                reason += "; exact barycentric feasibility proves disjointness"
            records.append(PairRecord(left,right,shared,"disjoint",ok or not exact.intersects,None,reason,status,exact.witness))
        else:
            records.append(PairRecord(left,right,shared,"disjoint",False,None,"duplicate tetrahedron or invalid shared-vertex count"))
    return ComplexPairInventory(tuple(records))

def audit_join_ball_pair_inventory(cert):
    anchors=audit_join_ball_geometric_anchors(cert)
    empty=ComplexPairInventory(())
    if not anchors.certified_anchor_compatibility:
        return JoinBallPairInventory(("invalid geometric anchors",),empty,empty,False,False)
    c=cert.combinatorial
    st,sp=_build(c.source_path,c.circle_vertices,cert.source_path_points,cert.circle_points)
    tt,tp=_build(c.target_path,c.circle_vertices,cert.target_path_points,cert.circle_points)
    volume=audit_join_ball_tetrahedra(cert)
    errors=volume.errors
    return JoinBallPairInventory(errors,_inventory(st,sp),_inventory(tt,tp),
        all(volume.source_signed_determinants),all(volume.target_signed_determinants))