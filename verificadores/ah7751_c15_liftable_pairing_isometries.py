#!/usr/bin/env python3
"""AH.7.751-C15 — liftable isometries from the quadratic extension data."""
from itertools import combinations, permutations, product

I4=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
MODELS={
 "M1":(((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),(0,1),(0,0,1,0)),
 "M2":(((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),(0,3),(0,1,0,0)),
 "M3":(((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),(0,3),(0,1,0,0)),
}
VEC=list(product(range(2),repeat=3))
def det2(A):
 return (A[0][0]*A[1][1]+A[0][1]*A[1][0])%2
def det3(A):
 a,b,c=A
 return (a[0]*(b[1]*c[2]+b[2]*c[1])
        +a[1]*(b[0]*c[2]+b[2]*c[0])
        +a[2]*(b[0]*c[1]+b[1]*c[0]))%2
def all_mats(n):
 return [tuple(tuple(bits[i*n+j] for j in range(n)) for i in range(n))
         for bits in product(range(2),repeat=n*n)]
GL2=[A for A in all_mats(2) if det2(A)]
GL3=[A for A in all_mats(3) if det3(A)]
def mv(A,x):
 return tuple(sum(A[i][j]*x[j] for j in range(len(x)))%2 for i in range(len(A)))
def inv(A):
 n=len(A); aug=[list(A[i])+[int(i==j) for j in range(n)] for i in range(n)]
 for c in range(n):
  p=next(i for i in range(c,n) if aug[i][c])
  aug[c],aug[p]=aug[p],aug[c]
  for i in range(n):
   if i!=c and aug[i][c]:
    aug[i]=[x^y for x,y in zip(aug[i],aug[c])]
 return tuple(tuple(row[n:]) for row in aug)
def beta(u,v):
 return ((u[0]*v[2]+u[2]*v[0])%2,
         (u[1]*v[2]+u[2]*v[1])%2)
def isometries():
 return [(A,B) for A in GL3 for B in GL2
         if all(beta(mv(A,u),mv(A,v))==mv(B,beta(u,v))
                for u in VEC for v in VEC)]
ISO=isometries()
def matvec_int(A,v):
 return tuple(sum(A[i][j]*v[j] for j in range(4)) for i in range(4))
def mod2(v): return tuple(x%2 for x in v)
def split_data(name,k):
 H,active,a=MODELS[name]
 K=tuple(tuple(H[i][j]-I4[i][j] for j in range(4)) for i in range(4))
 m=2**k
 # L_k basis: diagonal matrix with m in active coordinate positions.
 # q(y_i) = y_i^2 in L_k/2L_k; q(x) = g^2 in the same space.
 q1=tuple(int(i==active[0]) for i in range(4))
 q2=tuple(int(i==active[1]) for i in range(4))
 qx=tuple((a[i]//(m if i in active else 1)) for i in range(4))
 assert all((a[i]%(m if i in active else 1))==0 for i in range(4))
 # Commutators c_i = 2^(k-1) D_i, in L_k coordinates.
 c=[]
 for j in active:
  col=tuple(K[i][j] for i in range(4))
  scaled=tuple((2**(k-1))*x for x in col)
  coord=tuple(scaled[i]//(m if i in active else 1) for i in range(4))
  assert all(scaled[i]%(m if i in active else 1)==0 for i in range(4))
  c.append(mod2(coord))
 c1,c2=c
 # Complete the torsion basis (c1,c2) to a basis of L_k/2L_k.
 S=None
 for i,j in combinations(range(4),2):
  cols=(c1,c2,tuple(int(r==i) for r in range(4)),
        tuple(int(r==j) for r in range(4)))
  candidate=tuple(tuple(cols[col][row] for col in range(4)) for row in range(4))
  if det4(candidate):
   S=candidate;break
 assert S is not None
 Sinv=inv(S)
 def q(u):
  a0,b0,c0=u
  raw=tuple((a0*q1[r] ^ b0*q2[r] ^ c0*qx[r]
             ^ (a0*c0*c1[r]) ^ (b0*c0*c2[r])) for r in range(4))
  return mv(Sinv,raw)
 return q
def det4(A):
 # determinant over F_2; signs disappear.
 s=0
 for p in permutations(range(4)):
  term=1
  for i in range(4): term &= A[i][p[i]]
  s ^= term
 return s
def liftable(name,k):
 q=split_data(name,k); found=[]
 for A,B in ISO:
  ok=False
  # Center automorphism on (T, free quotient):
  # (t,f) -> (B t + F f, U f).
  for U in GL2:
   for flat in product(range(2),repeat=4):
    F=((flat[0],flat[1]),(flat[2],flat[3]))
    good=True
    for u in VEC:
     old=q(u); new=q(mv(A,u))
     predicted_t=tuple((mv(B,old[:2])[i]+mv(F,old[2:])[i])%2 for i in range(2))
     predicted_f=mv(U,old[2:])
     if new[:2]!=predicted_t or new[2:]!=predicted_f:
      good=False;break
    if good: ok=True;break
   if ok: break
  if ok: found.append((A,B))
 return found
def order_distribution(group):
 ident=tuple(tuple(int(i==j) for j in range(3)) for i in range(3))
 def mul(A,B):
  return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3))%2 for j in range(3)) for i in range(3))
 def power(A,n):
  out=ident
  for _ in range(n):out=mul(out,A)
  return out
 dist={}
 for A,B in group:
  order=next(n for n in range(1,9) if power(A,n)==ident)
  dist[order]=dist.get(order,0)+1
 return dist
def main():
 assert len(GL2)==6 and len(GL3)==168 and len(ISO)==24
 expected={
  ("M1",1):24,("M1",2):24,
  ("M2",1):8,("M2",2):24,
  ("M3",1):8,("M3",2):24,
 }
 for name in MODELS:
  for k in range(1,9):
   group=liftable(name,k)
   target=8 if name in ("M2","M3") and k==1 else 24
   assert len(group)==target,(name,k,len(group))
   if target==8:
    assert order_distribution(group)=={1:1,2:5,4:2}
   print(f"{name}, k={k}: liftable pairing isometries={target}; "
         f"group={'D8' if target==8 else 'S4'}")
 print("PASS: exact finite classification from integral square/commutator data.")
 print("M1: S4 for every k>=1. M2/M3: D8 at k=1, S4 for k>=2.")
 print("The image in Isom(beta) is classified; the full Aut(N_v) also")
 print("contains central automorphisms acting trivially on V and T.")
 print("Scope: canonical B_0 normalizers in encoded models M1-M3 only.")
if __name__=="__main__": main()
