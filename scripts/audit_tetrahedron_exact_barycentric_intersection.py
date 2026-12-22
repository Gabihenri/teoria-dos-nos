"""Exact rational feasibility of intersections of two tetrahedra."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

@dataclass(frozen=True)
class BarycentricIntersectionCertificate:
    intersects: bool
    left_weights: tuple[Fraction,...] | None
    right_weights: tuple[Fraction,...] | None
    witness: tuple[Fraction,Fraction,Fraction] | None
    basis_columns: tuple[int,...] | None

def _solve_square(matrix,rhs):
    n=len(rhs); a=[[Fraction(x) for x in matrix[i]]+[Fraction(rhs[i])] for i in range(n)]
    for col in range(n):
        pivot=next((r for r in range(col,n) if a[r][col]),None)
        if pivot is None: return None
        a[col],a[pivot]=a[pivot],a[col]
        scale=a[col][col]; a[col]=[x/scale for x in a[col]]
        for r in range(n):
            if r==col: continue
            factor=a[r][col]
            if factor: a[r]=[a[r][k]-factor*a[col][k] for k in range(n+1)]
    return tuple(a[i][-1] for i in range(n))

def exact_tetrahedron_intersection(left,right):
    """BFS enumeration for lambda,mu >=0, sum(lambda)=sum(mu)=1, Pλ=Qμ."""
    if len(left)!=4 or len(right)!=4: raise ValueError("each tetrahedron needs four vertices")
    columns=[]
    for p in left: columns.append((Fraction(p[0]),Fraction(p[1]),Fraction(p[2]),Fraction(1),Fraction(0)))
    for q in right: columns.append((-Fraction(q[0]),-Fraction(q[1]),-Fraction(q[2]),Fraction(0),Fraction(1)))
    rhs=(Fraction(0),Fraction(0),Fraction(0),Fraction(1),Fraction(1))
    for basis in combinations(range(8),5):
        matrix=[[columns[j][i] for j in basis] for i in range(5)]
        solution=_solve_square(matrix,rhs)
        if solution is None or any(x<0 for x in solution): continue
        weights=[Fraction(0)]*8
        for j,x in zip(basis,solution): weights[j]=x
        lam=tuple(weights[:4]); mu=tuple(weights[4:])
        witness=tuple(sum(lam[i]*left[i][k] for i in range(4)) for k in range(3))
        other=tuple(sum(mu[i]*right[i][k] for i in range(4)) for k in range(3))
        if witness==other:
            return BarycentricIntersectionCertificate(True,lam,mu,witness,tuple(basis))
    return BarycentricIntersectionCertificate(False,None,None,None,None)

def exact_intersection_extreme_points(left,right):
    """Enumerate exact intersection vertices via all feasible basic solutions."""
    if len(left)!=4 or len(right)!=4:
        raise ValueError("each tetrahedron needs four vertices")
    columns=[]
    for p in left:
        columns.append((Fraction(p[0]),Fraction(p[1]),Fraction(p[2]),Fraction(1),Fraction(0)))
    for q in right:
        columns.append((-Fraction(q[0]),-Fraction(q[1]),-Fraction(q[2]),Fraction(0),Fraction(1)))
    rhs=(Fraction(0),Fraction(0),Fraction(0),Fraction(1),Fraction(1))
    points={}
    for basis in combinations(range(8),5):
        matrix=[[columns[j][i] for j in basis] for i in range(5)]
        solution=_solve_square(matrix,rhs)
        if solution is None or any(x<0 for x in solution):
            continue
        weights=[Fraction(0)]*8
        for j,x in zip(basis,solution):
            weights[j]=x
        lam=tuple(weights[:4]); mu=tuple(weights[4:])
        if sum(lam)!=1 or sum(mu)!=1:
            continue
        p=tuple(sum(lam[i]*left[i][k] for i in range(4)) for k in range(3))
        q=tuple(sum(mu[i]*right[i][k] for i in range(4)) for k in range(3))
        if p==q:
            points[p]=(lam,mu)
    return tuple(sorted(points))

def exact_point_in_simplex(point,vertices):
    """Return exact barycentric weights if point belongs to simplex, else None."""
    m=len(vertices)
    if not 1<=m<=4:
        raise ValueError("simplex needs between one and four vertices")
    cols=[(Fraction(v[0]),Fraction(v[1]),Fraction(v[2]),Fraction(1)) for v in vertices]
    target=(Fraction(point[0]),Fraction(point[1]),Fraction(point[2]),Fraction(1))
    for rows in combinations(range(4),m):
        matrix=[[cols[j][i] for j in range(m)] for i in rows]
        rhs=[target[i] for i in rows]
        weights=_solve_square(matrix,rhs)
        if weights is None or any(x<0 for x in weights):
            continue
        if all(sum(weights[j]*cols[j][i] for j in range(m))==target[i] for i in range(4)):
            return tuple(weights)
    return None
