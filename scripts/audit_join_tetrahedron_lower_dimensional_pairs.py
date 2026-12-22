"""Exact conservative intersection checks for tetrahedron pairs.

For pairs sharing an edge or vertex, a strict separating plane through the
shared simplex certifies that the intersection is exactly that simplex.
For pairs with no common vertices, the 3D polyhedral SAT axes are used.
Pairs sharing a face are delegated to the shared-face criterion.
"""
from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations
from fractions import Fraction
from scripts.verify_join_ball_tetrahedra import _sub, _det

Point3=tuple[Fraction,Fraction,Fraction]
Tet=tuple[int,int,int,int]

@dataclass(frozen=True)
class LowerDimensionalPairAudit:
    errors: tuple[str,...]
    pairs_checked: int
    edge_pairs_certified: int
    vertex_pairs_certified: int
    disjoint_pairs_certified: int
    inconclusive_pairs: int

    @property
    def all_pairs_certified(self)->bool:
        return not self.errors and self.inconclusive_pairs==0

def _dot(a,b):
    return sum(a[i]*b[i] for i in range(3))

def _cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

def _subv(a,b):
    return tuple(a[i]-b[i] for i in range(3))

def _strictly_separated_on_axis(A,B,axis):
    pa=[_dot(p,axis) for p in A]; pb=[_dot(p,axis) for p in B]
    return max(pa)<min(pb) or max(pb)<min(pa)

def _face_normals(tet,points):
    result=[]
    for face in combinations(tet,3):
        a,b,c=(points[v] for v in face)
        n=_cross(_subv(b,a),_subv(c,a))
        if n!=(0,0,0): result.append(n)
    return result

def _edges(tet):
    return tuple((a,b) for a,b in combinations(tet,2))

def _disjoint_sat(left,right,points):
    A=[points[v] for v in left]; B=[points[v] for v in right]
    axes=_face_normals(left,points)+_face_normals(right,points)
    for a,b in _edges(left):
        u=_subv(points[b],points[a])
        for c,d in _edges(right):
            v=_subv(points[d],points[c])
            n=_cross(u,v)
            if n!=(0,0,0): axes.append(n)
    return any(_strictly_separated_on_axis(A,B,n) for n in axes)

def _fm_solution(inequalities):
    current=[tuple(Fraction(x) for x in row) for row in inequalities]
    levels=[]
    while current and len(current[0])>1:
        positive=[]; negative=[]; zero=[]
        for row in current:
            coeff=row[0]; rest=row[1:]
            if coeff>0: positive.append((coeff,rest))
            elif coeff<0: negative.append((coeff,rest))
            else: zero.append(rest)
        levels.append((positive,negative))
        nxt=list(zero)
        for p,up in positive:
            for n,un in negative:
                nxt.append(tuple((-n)*up[k]+p*un[k] for k in range(len(up))))
        normalized={}
        for row in nxt:
            coeffs=row[:-1]; rhs=row[-1]
            first=next((x for x in coeffs if x),None)
            if first is None:
                if rhs>0: return None
                continue
            scale=abs(first)
            key=tuple(x/scale for x in coeffs)+(rhs/scale,)
            normalized[key]=key
        current=list(normalized.values())
    if any(row[-1]>0 for row in current): return None
    solution=[Fraction(0)]*(3-len(levels))
    for positive,negative in reversed(levels):
        lower=[]; upper=[]
        for coeff,rest in positive:
            value=(rest[-1]-sum(rest[i]*solution[i] for i in range(len(solution))))/coeff
            lower.append(value)
        for coeff,rest in negative:
            value=(rest[-1]-sum(rest[i]*solution[i] for i in range(len(solution))))/coeff
            upper.append(value)
        lo=max(lower) if lower else None
        hi=min(upper) if upper else None
        if lo is not None and hi is not None:
            if lo>hi: return None
            x=(lo+hi)/2
        elif lo is not None: x=lo
        elif hi is not None: x=hi
        else: x=Fraction(0)
        solution.insert(0,x)
    return tuple(solution)

def _fm_feasible(inequalities):
    return _fm_solution(inequalities) is not None

def _separator_normal(left,right,shared,points):
    base=points[shared[0]]
    left_vectors=[_subv(points[v],base) for v in left if v not in shared]
    right_vectors=[_subv(points[v],base) for v in right if v not in shared]
    for orientation in (1,-1):
        inequalities=[]
        for v in left_vectors:
            inequalities.append(tuple(orientation*x for x in v)+(Fraction(1),))
        for v in right_vectors:
            inequalities.append(tuple(-orientation*x for x in v)+(Fraction(1),))
        if len(shared)==2:
            edge=_subv(points[shared[1]],base)
            inequalities.append(tuple(edge)+(Fraction(0),))
            inequalities.append(tuple(-x for x in edge)+(Fraction(0),))
        solution=_fm_solution(inequalities)
        if solution is not None:
            return tuple(orientation*x for x in solution)
    return None

def _separated_through_feature(left,right,shared,points):
    return _separator_normal(left,right,shared,points) is not None

@dataclass(frozen=True)
class FeatureSeparationCertificate:
    left_tetrahedron: tuple[int,int,int,int]
    right_tetrahedron: tuple[int,int,int,int]
    shared_vertices: tuple[int,...]
    normal: tuple[Fraction,Fraction,Fraction]

def collect_feature_separation_certificates(tetrahedra,points):
    certificates=[]
    for left,right in combinations(tetrahedra,2):
        shared=tuple(v for v in left if v in right)
        if len(shared) in (1,2):
            normal=_separator_normal(left,right,shared,points)
            if normal is not None:
                certificates.append(FeatureSeparationCertificate(left,right,shared,normal))
    return tuple(certificates)

def audit_lower_dimensional_tetrahedron_pairs(
    tetrahedra: tuple[Tet,...], points: dict[int,Point3]
)->LowerDimensionalPairAudit:
    errors=[]; edge_ok=vertex_ok=disjoint_ok=inconclusive=0
    pairs=0
    for left,right in combinations(tetrahedra,2):
        pairs+=1
        shared=tuple(v for v in left if v in right)
        if len(shared)==3:
            # Shared-face pairs are checked by the complementary-vertex side test.
            a,b,c=(points[v] for v in shared)
            dl=next(v for v in left if v not in shared)
            dr=next(v for v in right if v not in shared)
            sl=_det(_sub(points[dl],a),_sub(b,a),_sub(c,a))
            sr=_det(_sub(points[dr],a),_sub(b,a),_sub(c,a))
            if sl*sr<0: continue
            inconclusive+=1; errors.append("shared-face pair not strictly opposite"); continue
        if len(shared)==2:
            if _separated_through_feature(left,right,shared,points): edge_ok+=1
            else: inconclusive+=1; errors.append("shared-edge pair lacks a strict separating plane")
        elif len(shared)==1:
            if _separated_through_feature(left,right,shared,points): vertex_ok+=1
            else: inconclusive+=1; errors.append("shared-vertex pair lacks a strict separating plane")
        elif len(shared)==0:
            if _disjoint_sat(left,right,points): disjoint_ok+=1
            else: inconclusive+=1; errors.append("disjoint-vertex pair lacks a strict SAT separator")
        else:
            inconclusive+=1; errors.append("duplicate or invalid tetrahedron pair")
    return LowerDimensionalPairAudit(tuple(errors),pairs,edge_ok,vertex_ok,disjoint_ok,inconclusive)
