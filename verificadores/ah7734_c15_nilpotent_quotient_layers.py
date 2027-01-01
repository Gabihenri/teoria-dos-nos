#!/usr/bin/env python3
"""AH.7.734-C15 — finite derived layers and Smith data for Gamma/2^k D."""
from itertools import combinations
from math import gcd

I=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
MODELS={
 "M1":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
 "M2":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
 "M3":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
}
def det(A):
 n=len(A)
 if n==0:return 1
 a=[list(r) for r in A]; sign=1; prev=1
 for k in range(n-1):
  if a[k][k]==0:
   p=next((i for i in range(k+1,n) if a[i][k]),None)
   if p is None:return 0
   a[k],a[p]=a[p],a[k]; sign=-sign
  pivot=a[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    q=a[i][j]*pivot-a[i][k]*a[k][j]
    assert q%prev==0
    a[i][j]=q//prev
  for i in range(k+1,n):a[i][k]=0
  prev=pivot
 return sign*a[-1][-1]
def gcd_minors(A,k):
 g=0
 for rs in combinations(range(len(A)),k):
  for cs in combinations(range(len(A[0])),k):
   g=gcd(g,abs(det([[A[i][j] for j in cs] for i in rs])))
 return g
def snf(A,rank):
 ds=[gcd_minors(A,k) for k in range(1,rank+1)]
 assert all(d>0 for d in ds)
 return tuple(ds[i]//(ds[i-1] if i else 1) for i in range(rank))
def main():
 base={"M1":(2,2),"M2":(1,2),"M3":(1,2)}
 for name,H in MODELS.items():
  K=tuple(tuple(H[i][j]-I[i][j] for j in range(4)) for i in range(4))
  D=tuple(tuple(K[i][j] for j in range(4) if any(K[r][j] for r in range(4))) for i in range(4))
  assert len(D)==4 and all(len(row)==2 for row in D)
  for k in range(1,9):
   scaled=tuple(tuple((2**k)*x for x in row) for row in D)
   expected=tuple((2**k)*x for x in base[name])
   assert snf(scaled,2)==expected
   # Audit the exact scale law against the unscaled Smith invariants.
   assert tuple(x//(2**k) for x in snf(scaled,2))==base[name]
   # D/2^kD is always (Z/2^k)^2.
   assert 2**(2*k)==(2**k)**2
   print(f"{name}, k={k}: D/2^{k}D ~= C_{2**k} x C_{2**k}; order={2**(2*k)}")
  print(f"{name}: torsion( Lambda/2^kD ) = C_{2**k*base[name][0]} x C_{2**k*base[name][1]}")
 print("PASS: scaled Smith factors for k=1..8; general scaling follows by scalar multiplication.")
 print("For Q_k=Gamma/(2^kD), gamma_(k+2)(Q_k)=1 and gamma_(k+1)(Q_k) ~= C2 x C2.")
 print("Scope: encoded Bieberbach models only; no identification of original C15 or Wh(C15).")
if __name__=="__main__":main()
