"""Complete pair inventory with independently checkable exact certificates."""
from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations
from fractions import Fraction
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate, audit_join_ball_geometric_anchors
from scripts.audit_join_tetrahedron_lower_dimensional_pairs import _separator_normal, _disjoint_sat, _subv, _dot, _face_normals, _edges, _cross
from scripts.verify_join_ball_tetrahedra import _sub, _det, audit_join_ball_tetrahedra
from scripts.audit_tetrahedron_exact_barycentric_intersection import exact_tetrahedron_intersection, exact_intersection_extreme_points, exact_point_in_simplex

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
    intersection_vertices: tuple[tuple[Fraction,Fraction,Fraction],...] = ()
    separation_gap: Fraction | None = None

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

def _strict_separating_axis(left,right,points):
    """Return an exact SAT axis and positive projection gap, or None."""
    A=[points[v] for v in left]; B=[points[v] for v in right]
    axes=_face_normals(left,points)+_face_normals(right,points)
    for a,b in _edges(left):
        u=_subv(points[b],points[a])
        for c,d in _edges(right):
            v=_subv(points[d],points[c])
            n=_cross(u,v)
            if n!=(0,0,0): axes.append(n)
    for axis in axes:
        pa=[_dot(p,axis) for p in A]; pb=[_dot(p,axis) for p in B]
        gap=max(min(pb)-max(pa),min(pa)-max(pb))
        if gap>0:
            return tuple(Fraction(x) for x in axis),Fraction(gap)
    return None

def verify_separation_witness(left,right,points,normal,claimed_gap):
    if normal is None or claimed_gap is None or tuple(normal)==(0,0,0):
        return False
    A=[points[v] for v in left]; B=[points[v] for v in right]
    pa=[_dot(p,normal) for p in A]; pb=[_dot(p,normal) for p in B]
    actual=max(min(pb)-max(pa),min(pa)-max(pb))
    return actual>0 and actual==claimed_gap

def _disjoint_pair_certified(sat_disjoint: bool, exact_intersects: bool) -> bool:
    return sat_disjoint and not exact_intersects

def _inventory(tets,points):
    records=[]
    for left,right in combinations(tets,2):
        shared=tuple(v for v in left if v in right)
        if len(shared) in (1,2,3):
            kind={1:"vertex",2:"edge",3:"face"}[len(shared)]
            left_points=[points[v] for v in left]
            right_points=[points[v] for v in right]
            extremes=exact_intersection_extreme_points(left_points,right_points)
            shared_simplex=[points[v] for v in shared]
            memberships=[exact_point_in_simplex(p,shared_simplex) for p in extremes]
            ok=bool(extremes) and all(w is not None for w in memberships)
            reason=("exact intersection equals the shared simplex" if ok else
                    "intersection has an extreme point outside the shared simplex" if extremes else
                    "intersection feasibility/extreme-point enumeration inconclusive")
            records.append(PairRecord(left,right,shared,kind,ok,None,reason,
                                      "intersecting" if extremes else "disjoint",
                                      extremes[0] if extremes else None,tuple(extremes)))
        elif len(shared)==0:
            margins=_sat_axis_margins(left,right,points)
            separator=_strict_separating_axis(left,right,points)
            sat_disjoint=separator is not None
            exact=exact_tetrahedron_intersection([points[v] for v in left],[points[v] for v in right])
            status="intersecting" if exact.intersects else "disjoint"
            ok=_disjoint_pair_certified(sat_disjoint,exact.intersects)
            if exact.intersects and sat_disjoint:
                reason="CONTRADICTION: SAT reports strict separation but exact barycentric system has an intersection witness"
            elif exact.intersects:
                reason="exact barycentric witness proves geometric intersection"
            elif sat_disjoint:
                reason="SAT and exact barycentric infeasibility agree: disjointness certified"
            else:
                reason="exact barycentric infeasibility found, but no strict SAT axis; conservative unresolved classification"
            records.append(PairRecord(left,right,shared,"disjoint",ok,separator[0] if separator else None,reason,status,exact.witness,(),separator[1] if separator else None))
        else:
            records.append(PairRecord(left,right,shared,"disjoint",False,None,"duplicate tetrahedron or invalid shared-vertex count"))
    return ComplexPairInventory(tuple(records))


@dataclass(frozen=True)
class SeparationWitnessCoverage:
    errors: tuple[str,...]
    source_checked: int
    target_checked: int
    @property
    def complete(self):
        return not self.errors

def audit_separation_witness_coverage(cert):
    anchors=audit_join_ball_geometric_anchors(cert)
    if not anchors.certified_anchor_compatibility:
        return SeparationWitnessCoverage(("invalid geometric anchors",),0,0)
    c=cert.combinatorial
    st,sp=_build(c.source_path,c.circle_vertices,cert.source_path_points,cert.circle_points)
    tt,tp=_build(c.target_path,c.circle_vertices,cert.target_path_points,cert.circle_points)
    errors=[]
    checked=[]
    for label,tets,points in (("source",st,sp),("target",tt,tp)):
        inventory=_inventory(tets,points)
        count=0
        for r in inventory.records:
            if r.kind!="disjoint" or not r.certified:
                continue
            if r.normal is None or r.separation_gap is None:
                errors.append(f"{label}: certified disjoint pair {r.left}/{r.right} lacks a stored SAT witness")
                continue
            if not verify_separation_witness(r.left,r.right,points,r.normal,r.separation_gap):
                errors.append(f"{label}: stored SAT witness failed independent recomputation for {r.left}/{r.right}")
                continue
            count+=1
        checked.append(count)
    return SeparationWitnessCoverage(tuple(errors),checked[0],checked[1])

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
@dataclass(frozen=True)
class PairInventorySummary:
    total: int
    by_kind: tuple[tuple[str,int],...]
    certified_by_kind: tuple[tuple[str,int],...]
    unresolved_pairs: tuple[tuple[tuple[int,...],tuple[int,...],str,str],...]
    intersecting_disjoint_pairs: tuple[tuple[tuple[int,...],tuple[int,...],tuple[Fraction,Fraction,Fraction]],...]

def summarize_pair_inventory(inventory: ComplexPairInventory) -> PairInventorySummary:
    kinds=("face","edge","vertex","disjoint")
    unresolved=tuple((r.left,r.right,r.kind,r.reason) for r in inventory.records if not r.certified)
    intersecting=tuple((r.left,r.right,r.witness) for r in inventory.records
                       if r.kind=="disjoint" and r.intersection_status=="intersecting" and r.witness is not None)
    return PairInventorySummary(
        len(inventory.records),
        tuple((k,sum(r.kind==k for r in inventory.records)) for k in kinds),
        tuple((k,sum(r.kind==k and r.certified for r in inventory.records)) for k in kinds),
        unresolved,
        intersecting,
    )

def summarize_join_ball_pair_inventory(report: JoinBallPairInventory):
    return {
        "errors": report.errors,
        "source": summarize_pair_inventory(report.source),
        "target": summarize_pair_inventory(report.target),
        "source_nondegenerate": report.source_nondegenerate,
        "target_nondegenerate": report.target_nondegenerate,
        "all_pairs_certified": report.all_pairs_certified,
    }
