#!/usr/bin/env python3
"""AH.7.826-C15: classify integral involutions in Gamma(2)."""
from itertools import product
I=((1,0),(0,1)); D=((1,0),(0,-1))
def mm(A,B):
 return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inv(A):
 d=det(A);assert abs(d)==1
 return ((A[1][1]//d,-A[0][1]//d),(-A[1][0]//d,A[0][0]//d))
def mod(A):return tuple(tuple(x%2 for x in row) for row in A)
def sub(A,B):return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
def gcd(a,b):
 while b:a,b=b,a%b
 return abs(a)
def primitive(v):return gcd(v[0],v[1])==1
def eigvec(X,lam):
 # For noncentral involution, solve a primitive integer vector in ker(X-lam I).
 A=sub(X,((lam,0),(0,lam)))
 rows=[r for r in A if r!=(0,0)]
 assert rows
 a,b=rows[0]
 if a==0:v=(1,0)
 elif b==0:v=(0,1)
 else:v=(b//gcd(a,b),-a//gcd(a,b))
 assert primitive(v)
 assert tuple(sum(A[i][j]*v[j] for j in range(2)) for i in range(2))==(0,0)
 return v
def all_gl2f2():
 return {mod(A) for a,b,c,d in product(range(2),repeat=4)
         if (A:=((a,b),(c,d))) and (a*d-b*c)%2==1}
def main():
 residues=all_gl2f2();assert len(residues)==6
 reps=[
  ((1,0),(0,1)),
  ((1,1),(0,1)),
  ((0,1),(1,0)),
  ((1,0),(1,1)),
  ((1,1),(1,0)),
  ((0,1),(1,1)),
 ]
 xs={}
 for P in reps:
  assert abs(det(P))==1
  X=mm(mm(P,D),inv(P))
  assert mm(X,X)==I and mod(X)==mod(I)
  assert X not in (I,((-1,0),(0,-1)))
  xs[mod(P)]=X
 assert set(xs)==residues and len(set(xs.values()))==6
 # Verify the six representatives are pairwise non-conjugate in Gamma(2):
 # their P mod 2 labels differ, which is invariant under left multiplication
 # by Gamma(2). Check the classification theorem on a broad exact box.
 checked=0;classes=set()
 for a,b,c,d in product(range(-20,21),repeat=4):
  X=((a,b),(c,d))
  if abs(det(X))!=1 or mm(X,X)!=I or mod(X)!=mod(I):continue
  if X in (I,((-1,0),(0,-1))):continue
  p=eigvec(X,1);q=eigvec(X,-1)
  P=((p[0],q[0]),(p[1],q[1]))
  assert abs(det(P))==1,(X,p,q,det(P))
  assert mm(mm(P,D),inv(P))==X
  assert mod(P) in residues
  classes.add(mod(P));checked+=1
 assert classes==residues
 print("GL(2,F2) residues:",len(residues))
 print("Canonical reflection classes under Gamma(2):",len(xs))
 for j,(r,X) in enumerate(sorted(xs.items()),1):
  print(f"  class {j}: P mod 2={r}; X={X}")
 print(f"Checked {checked} noncentral involutions in [-20,20]^4; all had unimodular eigenbasis.")
 print("THEOREM: every noncentral X in GL(2,Z), X^2=I, X=I mod 2, is P diag(1,-1) P^-1 with P in GL(2,Z).")
 print("THEOREM: Gamma(2)-conjugacy classes of such reflections are indexed bijectively by GL(2,F2), hence exactly six.")
 print("CENTRAL CASES: I and -I are the two additional involutions.")
 print("LIMIT: classifies involutions in Gamma(2), not the D8 twist fibers or all sections of Aut(N_v).")
if __name__=="__main__":main()
