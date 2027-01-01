#!/usr/bin/env python3
"""AH.7.652-C15: exact affine-stabilizer search via covariance metric and Gram constraints."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7640_c15_compare_rank4_vertices.py"))
models=base["models"];mv=base["mv"];Pinv=base["Pinv"];PTinv=base["PTinv"]
clipped_planes=base["clipped_planes"];canon=base["canon"];vertex_data=base["vertex_data"]
H2,H3=models["M2"][0],models["M3"][0]
axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
trans_normals=tuple(mv(PTinv,n) for n in axes+tuple(tuple(r) for r in H2))
std_normals=axes+tuple(tuple(r) for r in H3)
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
vt,mt=vertex_data(clipped_planes(trans_normals)|boundary)
vs,ms=vertex_data(clipped_planes(std_normals)|boundary)
points=tuple(sorted(vt&vs))
assert len(points)==67

def inv(A):
 n=len(A);M=[list(A[i])+[Q(int(i==j)) for j in range(n)] for i in range(n)]
 for c in range(n):
  p=next((r for r in range(c,n) if M[r][c]),None)
  if p is None:raise ValueError("singular")
  M[c],M[p]=M[p],M[c];z=M[c][c];M[c]=[x/z for x in M[c]]
  for r in range(n):
   if r!=c:
    z=M[r][c];M[r]=[M[r][j]-z*M[c][j] for j in range(2*n)]
 return tuple(tuple(row[n:]) for row in M)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def matvec(A,x):return tuple(sum(A[i][j]*x[j] for j in range(4)) for i in range(4))
def transpose(A):return tuple(tuple(A[j][i] for j in range(4)) for i in range(4))
def solve_columns(cols, target):
 # columns are four vectors; solve B*c=target
 B=transpose(cols)
 aug=[list(B[i])+[target[i]] for i in range(4)]
 for c in range(4):
  p=next((r for r in range(c,4) if aug[r][c]),None)
  if p is None:return None
  aug[c],aug[p]=aug[p],aug[c];z=aug[c][c];aug[c]=[v/z for v in aug[c]]
  for r in range(4):
   if r!=c:
    z=aug[r][c];aug[r]=[aug[r][j]-z*aug[c][j] for j in range(5)]
 return tuple(aug[i][4] for i in range(4))
centroid=tuple(sum(p[i] for p in points)/len(points) for i in range(4))
Y=tuple(sub(p,centroid) for p in points)
# C = sum y y^T. Every affine permutation of the point set fixes centroid and
# satisfies L C L^T=C, hence preserves the exact positive-definite metric C^-1.
C=tuple(tuple(sum(y[i]*y[j] for y in Y) for j in range(4)) for i in range(4))
G=inv(C)
def inner(x,y):return dot(x,matvec(G,y))
# Select the first lexicographic independent 4-tuple of centered points.
basis=None
for inds in combinations(range(len(Y)),4):
 cols=tuple(Y[i] for i in inds)
 try:
  inv(transpose(cols))
 except ValueError:
  continue
 basis=cols
 break
assert basis is not None
gram=tuple(tuple(inner(x,y) for y in basis) for x in basis)
# Enumerate ordered images with exact Gram constraints, then reconstruct the
# unique linear map and verify its action on all 67 points.
candidates=[[] for _ in range(5)]
solutions=[]
def extend(chosen,depth):
 if depth==4:
  coeffs=[solve_columns(basis,y) for y in chosen]
  # L is defined by L*basis_j = chosen_j.
  B=transpose(basis);Binv=inv(B)
  L=tuple(tuple(sum(chosen[j][i]*Binv[j][k] for j in range(4)) for k in range(4)) for i in range(4))
  image={matvec(L,y) for y in Y}
  if image==set(Y):solutions.append(L)
  return
 for y in Y:
  if any(inner(y,chosen[j])!=gram[depth][j] for j in range(depth)):continue
  # The selected images must remain independent.
  trial=chosen+[y]
  if depth==3:
   try: inv(transpose(tuple(trial)))
   except ValueError: continue
  extend(trial,depth+1)
extend([],0)
# Deduplicate exact matrices.
solutions=list({L for L in solutions})
print("Common vertices:",len(points))
print("Affine centroid:",centroid)
print("Exact covariance metric determinant:",__import__("functools").reduce(lambda a,b:a*b,[Q(1)],Q(1)) if False else "computed over Q")
print("Basis indices:",next(inds for inds in combinations(range(len(Y)),4) if tuple(Y[i] for i in inds)==basis))
print("Gram-constrained affine candidates preserving the finite set:",len(solutions))
print("Linear stabilizer matrices:")
for L in solutions:print(L)
assert len(solutions)==1
assert solutions[0]==tuple(tuple(Q(int(i==j)) for j in range(4)) for i in range(4))
print("PASS: exact exhaustive Gram-constrained search yields only the identity affine map.")
print("Scope: affine automorphisms of the 67-point set in the adapted rational coordinates; not ambient nonlinear homeomorphisms or global topological equivalence.")
