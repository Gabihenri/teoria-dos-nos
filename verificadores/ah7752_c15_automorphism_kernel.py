#!/usr/bin/env python3
"""AH.7.752-C15 — kernel of Aut(N_v) -> Isom(beta), via center stabilizers."""
from itertools import combinations, permutations, product
from math import prod

I4=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
MODELS={
 "M1":(((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),(0,1),(0,0,1,0)),
 "M2":(((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),(0,3),(0,1,0,0)),
 "M3":(((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),(0,3),(0,1,0,0)),
}
VEC=list(product(range(2),repeat=3))
def det2(A): return (A[0][0]*A[1][1]+A[0][1]*A[1][0])%2
def all_mats(n):
 return [tuple(tuple(bits[i*n+j] for j in range(n)) for i in range(n))
         for bits in product(range(2),repeat=n*n)]
GL2=[A for A in all_mats(2) if det2(A)]
def mv(A,x):
 return tuple(sum(A[i][j]*x[j] for j in range(len(x)))%2 for i in range(len(A)))
def inv(A):
 n=len(A); aug=[list(A[i])+[int(i==j) for j in range(n)] for i in range(n)]
 for c in range(n):
  p=next(i for i in range(c,n) if aug[i][c]); aug[c],aug[p]=aug[p],aug[c]
  for i in range(n):
   if i!=c and aug[i][c]: aug[i]=[x^y for x,y in zip(aug[i],aug[c])]
 return tuple(tuple(row[n:]) for row in aug)
def det4(A):
 s=0
 for p in permutations(range(4)):
  term=1
  for i in range(4): term &= A[i][p[i]]
  s ^= term
 return s
def split_data(name,k):
 H,active,a=MODELS[name]; m=2**k
 K=tuple(tuple(H[i][j]-I4[i][j] for j in range(4)) for i in range(4))
 q1=tuple(int(i==active[0]) for i in range(4))
 q2=tuple(int(i==active[1]) for i in range(4))
 qx=tuple(a[i]//(m if i in active else 1) for i in range(4))
 assert all(a[i]%(m if i in active else 1)==0 for i in range(4))
 cs=[]
 for j in active:
  col=tuple(K[i][j] for i in range(4)); scaled=tuple(2**(k-1)*x for x in col)
  coord=tuple(scaled[i]//(m if i in active else 1) for i in range(4))
  assert all(scaled[i]%(m if i in active else 1)==0 for i in range(4))
  cs.append(tuple(x%2 for x in coord))
 c1,c2=cs; S=None
 for i,j in combinations(range(4),2):
  cols=(c1,c2,tuple(int(r==i) for r in range(4)),tuple(int(r==j) for r in range(4)))
  cand=tuple(tuple(cols[col][row] for col in range(4)) for row in range(4))
  if det4(cand): S=cand; break
 assert S is not None
 Sinv=inv(S)
 def q(u):
  a0,b0,c0=u
  raw=tuple((a0*q1[r]^b0*q2[r]^c0*qx[r]^
             (a0*c0*c1[r])^(b0*c0*c2[r])) for r in range(4))
  return mv(Sinv,raw)
 return q

def main():
 assert len(GL2)==6
 for name in MODELS:
  for k in range(1,9):
   q=split_data(name,k)
   # Kernel elements induce C(t,f)=(t+Ff,Uf) on Z/2Z,
   # with identity action on the characteristic commutator subgroup T.
   # Fix all three square classes q(e_i), not only q(e_3).
   qvals=[q((1,0,0)),q((0,1,0)),q((0,0,1))]
   free=[z[2:] for z in qvals]
   stabilizers=[]
   for U in GL2:
    if any(mv(U,f)!=f for f in free): continue
    for flat in product(range(2),repeat=4):
     F=((flat[0],flat[1]),(flat[2],flat[3]))
     if all(mv(F,f)==(0,0) for f in free):
      stabilizers.append((U,F))
   expected=1 if name in ("M2","M3") and k==1 else 8
   assert len(stabilizers)==expected,(name,k,free,len(stabilizers))
   print(f"{name}, k={k}: free square vectors={free}; residue stabilizer size={expected}")
 print("PASS: exact mod-2 stabilizer enumeration for all models, k=1..8.")
 print("Kernel description: {(U,F): U f_i=f_i mod2 and F f_i=0 for all three square vectors}.")
 print("The integral kernel is infinite; it contains the principal congruence subgroup Gamma(2).")
 print("This is the kernel of the action on V and T, not all of Aut(N_v).")
 print("Scope: canonical B_0 normalizers in encoded M1-M3.")
if __name__=="__main__": main()
