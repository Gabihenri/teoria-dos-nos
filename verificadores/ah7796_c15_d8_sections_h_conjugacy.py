#!/usr/bin/env python3
"""AH.7.796-C15: enumerate D8 sections in the exceptional M2/M3, k=1 cases."""
import importlib.util
from pathlib import Path
from itertools import product

def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
base=load("ah790","ah7790_c15_full_s4_coxeter_lifts.py")
sec=load("ah791","ah7791_c15_s4_sections_h_conjugacy.py")
ah=sec.ah;ext=sec.ext
VEC=list(product(range(2),repeat=3))
I3=((1,0,0),(0,1,0),(0,0,1));I2=((1,0),(0,1))
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%2 for j in range(len(B[0]))) for i in range(len(A)))
ID=(I3,I2)
def mul(x,y):return mm(x[0],y[0]),mm(x[1],y[1])
def power(x,n):
 z=ID
 for _ in range(n):z=mul(z,x)
 return z
def order(x):
 return next(n for n in range(1,9) if power(x,n)==ID)
def key(F):return tuple(F(x) for x in base.GEN)
def compose(F,G):return base.compose(F,G)
def det_int4(A):
 from itertools import permutations
 total=0
 for p in permutations(range(4)):
  inv=sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
  term=(-1)**inv
  for i in range(4):term*=A[i][p[i]]
  total+=term
 return total
def data_basis(name,k):
 H,active,a=ah.MODELS[name];m=2**k
 K=tuple(tuple(H[i][j]-int(i==j) for j in range(4)) for i in range(4))
 ncols=[]
 for j in active:
  col=tuple((m*K[i][j])//(m if i in active else 1) for i in range(4))
  assert all((m*K[i][j])%(m if i in active else 1)==0 for i in range(4))
  assert all(x%2==0 for x in col)
  ncols.append(tuple(x//2 for x in col))
 S=None
 from itertools import combinations
 for i,j in combinations(range(4),2):
  cols=(ncols[0],ncols[1],tuple(int(r==i) for r in range(4)),tuple(int(r==j) for r in range(4)))
  cand=tuple(tuple(cols[col][row] for col in range(4)) for row in range(4))
  if abs(det_int4(cand))==1:S=cand;break
 assert S is not None
 aug=[[float(S[i][j]) for j in range(4)]+[float(i==j) for j in range(4)] for i in range(4)]
 for j in range(4):
  p=next(i for i in range(j,4) if aug[i][j]);aug[j],aug[p]=aug[p],aug[j]
  q=aug[j][j];aug[j]=[x/q for x in aug[j]]
  for i in range(4):
   if i!=j:
    q=aug[i][j];aug[i]=[x-q*y for x,y in zip(aug[i],aug[j])]
 Sinv=tuple(tuple(int(round(x)) for x in row[4:]) for row in aug)
 qs=[]
 for q in (tuple(int(i==active[0]) for i in range(4)),tuple(int(i==active[1]) for i in range(4)),tuple(a[i]//(m if i in active else 1) for i in range(4))):
  qs.append(base.matvec(Sinv,q))
 return tuple(qs),S,Sinv
def split_basis_mod2(name,k):
 H,active,a=ah.MODELS[name];m=2**k
 K=tuple(tuple(H[i][j]-int(i==j) for j in range(4)) for i in range(4))
 c=[]
 for j in active:
  scaled=tuple((2**(k-1))*K[i][j] for i in range(4))
  coord=tuple(scaled[i]//(m if i in active else 1) for i in range(4))
  assert all(scaled[i]%(m if i in active else 1)==0 for i in range(4))
  c.append(tuple(x%2 for x in coord))
 S=None
 from itertools import combinations
 for i,j in combinations(range(4),2):
  cols=(c[0],c[1],tuple(int(r==i) for r in range(4)),tuple(int(r==j) for r in range(4)))
  cand=tuple(tuple(cols[col][row] for col in range(4)) for row in range(4))
  if ah.det4(cand):S=cand;break
 assert S is not None
 return S
def transform_center_candidate(name,k,B,U,F):
 _,S790,Sinv790=data_basis(name,k)
 S751=split_basis_mod2(name,k)
 P=base.mm(tuple(tuple(x%2 for x in row) for row in Sinv790),S751,2)
 Pinv=ah.inv(P)
 C1=(
  (B[0][0],B[0][1],F[0][0],F[0][1]),
  (B[1][0],B[1][1],F[1][0],F[1][1]),
  (0,0,U[0][0],U[0][1]),
  (0,0,U[1][0],U[1][1])
 )
 C2=base.mm(base.mm(P,C1,2),Pinv,2)
 assert C2[2][0]==C2[2][1]==C2[3][0]==C2[3][1]==0
 B2=tuple(tuple(C2[i][j] for j in range(2)) for i in range(2))
 F2=tuple(tuple(C2[i][j+2] for j in range(2)) for i in range(2))
 U2=tuple(tuple(C2[i+2][j+2] for j in range(2)) for i in range(2))
 assert abs(base.det2(U2))==1
 return B2,U2,F2
def main():
 cases=[("M2",1),("M3",1)]
 taus=list(product(range(2),repeat=6))
 for name,k in cases:
  qs,S790,Sinv790=data_basis(name,k);qmod=ah.split_data(name,k);G=set(ah.liftable(name,k))
  P=base.mm(tuple(tuple(x%2 for x in row) for row in Sinv790),split_basis_mod2(name,k),2)
  for u0 in VEC:
   assert base.matvec(P,qmod(u0),2)==tuple(x%2 for x in base.q_int(qs,u0)),(name,k,"quadratic basis conversion",u0,P,qmod(u0),base.q_int(qs,u0))
  assert len(G)==8
  pair=None
  for r,s in product(G,repeat=2):
   if order(r)==4 and order(s)==2 and mul(mul(s,r),s)==power(r,3):
    pair=(r,s);break
  assert pair is not None,(name,k,"D8 generators")
  r,s=pair
  def lifts(g,n):
   A,B=g;out=[]
   for U,F,_ in ext.center_candidates(qmod,A,B):
    B2,U2,F2=transform_center_candidate(name,k,B,U,F)
    diffs=[]
    for i in range(3):
     e=tuple(int(j==i) for j in range(3));Ae=base.matvec(A,e,2)
     diffs.append(base.zsub(base.center_map(B2,F2,U2,qs[i]),base.q_int(qs,Ae)))
    if not all(d[:2]==(0,0) and d[2]%2==0 and d[3]%2==0 for d in diffs):
     print(f"  integral obstruction for {name}, k={k}, quotient element: B={B2}, U={U2}, F={F2}, diffs={diffs}")
     continue
    for tau in taus:
     L=base.exact_lift(qs,A,B2,U2,F2,tau)
     if base.identity(base.power(L,n)):out.append(L)
   return out
  R=lifts(r,4);S=lifts(s,2)
  assert R and S,(name,k,len(R),len(S),"integral center-map candidates",sum(1 for A,B in [r,s] for U,F,_ in ext.center_candidates(qmod,A,B) if True))
  sections=[]
  for x in R:
   for y in S:
    # s r s r = 1 is equivalent to srs=r^{-1}, given s^2=1.
    if base.identity(compose(compose(compose(y,x),y),x)):
     sections.append((x,y))
  assert sections,(name,k,"no D8 sections")
  keys=[tuple(key(L) for L in sec0) for sec0 in sections]
  lookup={v:i for i,v in enumerate(keys)}
  h_orbit={};orbit_sizes=[]
  for i,S0 in enumerate(sections):
   if i in h_orbit:continue
   oi=len(orbit_sizes);orb=set()
   for tau in taus:
    H=sec.twist(tau)
    T=tuple(compose(compose(H,L),H) for L in S0)
    kk=tuple(key(L) for L in T)
    assert kk in lookup,(name,k,"H conjugate section missing")
    j=lookup[kk];orb.add(j);h_orbit[j]=oi
   orbit_sizes.append(len(orb))
  assert len(h_orbit)==len(sections)
  hist={n:orbit_sizes.count(n) for n in sorted(set(orbit_sizes))}
  print(f"{name}, k={k}: D8 sections={len(sections)}; H-orbits={len(orbit_sizes)}; H-orbit histogram={hist}; lift counts R={len(R)}, S={len(S)}.")
 print("PASS: exact D8 section relations and H-conjugacy orbits verified for M2/M3, k=1.")
 print("LIMIT: conjugation by C0=Gamma(2) and by full Aut(N) remains for a subsequent stage.")
if __name__=="__main__":main()
