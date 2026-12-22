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

def _separated_through_feature(left,right,shared,points):
    base=points[shared[0]]
    left_vectors=[_subv(points[v],base) for v in left if v not in shared]
    right_vectors=[_subv(points[v],base) for v in right if v not in shared]
    all_vectors=left_vectors+right_vectors
    axes=[]
    if len(shared)==2:
        edge=_subv(points[shared[1]],base)
        for v in all_vectors:
            n=_cross(edge,v)
            if n!=(0,0,0): axes.append(n)
    elif len(shared)==1:
        for a,b in combinations(all_vectors,2):
            n=_cross(a,b)
            if n!=(0,0,0): axes.append(n)
    # A strict feasible normal can lie between extreme candidate rays;
    # include pairwise sums to sample interiors of the exact polyhedral cone.
    aggregate=tuple(sum(v[i] for v in left_vectors)-sum(v[i] for v in right_vectors) for i in range(3))
    if aggregate!=(0,0,0): axes.append(aggregate)
    boundary_axes=list(axes)
    for a,b in combinations(boundary_axes,2):
        candidate=tuple(a[i]+b[i] for i in range(3))
        if candidate!=(0,0,0): axes.append(candidate)
    for n in axes:
        L=[_dot(v,n) for v in left_vectors]
        R=[_dot(v,n) for v in right_vectors]
        if (all(x>0 for x in L) and all(x<0 for x in R)) or (all(x<0 for x in L) and all(x>0 for x in R)):
            return True
    return False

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
            sl=_det(_sub(points[dl],a),_sub(points[b],a),_sub(points[c],a))
            sr=_det(_sub(points[dr],a),_sub(points[b],a),_sub(points[c],a))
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
