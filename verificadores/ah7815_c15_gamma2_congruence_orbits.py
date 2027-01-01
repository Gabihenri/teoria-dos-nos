#!/usr/bin/env python3
"""AH.7.815-C15: finite congruence invariants for Gamma(2)-orbits."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
prev=load("ah813","ah7813_c15_integral_centralizers_reflection_classes.py")
d8=prev.d8;base=prev.base;ah=prev.ah;ext=prev.ext
I2=((1,0),(0,1))
def mm(A,B,n):
 return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2))%n for j in range(2)) for i in range(2))
def inv(A,n):
 d=(A[0][0]*A[1][1]-A[0][1]*A[1][0])%n
 assert d in (1,n-1)
 q=d
 return (((A[1][1]*q)%n,(-A[0][1]*q)%n),((-A[1][0]*q)%n,(A[0][0]*q)%n))
def norm(A,n):return tuple(tuple(x%n for x in row) for row in A)
def pair_action(U,pair,n):
 Ui=inv(U,n)
 return mm(mm(U,pair[0],n),Ui,n),mm(mm(U,pair[1],n),Ui,n)
def generated_gamma2_image(n):
 gens=[((1,2%n),(0,1)),((1,0),(2%n,1)),((n-1,0),(0,n-1)),((n-1,0),(0,1))]
 gens=[norm(g,n) for g in gens]
 group={norm(I2,n)};front=[norm(I2,n)]
 while front:
  x=front.pop()
  for g in gens:
   y=mm(x,g,n)
   if y not in group:group.add(y);front.append(y)
 return group
def main():
 for n in (4,8):
  G2=generated_gamma2_image(n)
  print(f"mod {n}: generated Gamma(2) image size={len(G2)}")
  assert all(all(U[i][j]%2==int(i==j) for i in range(2) for j in range(2)) for U in G2)
  assert all((U[0][0]*U[1][1]-U[0][1]*U[1][0])%n in (1,n-1) for U in G2)
  for name in ("M2","M3"):
   k=1;qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k);G=set(ah.liftable(name,k))
   r,s=next((r,s) for r,s in product(G,repeat=2)
    if d8.order(r)==4 and d8.order(s)==2 and d8.mul(d8.mul(s,r),s)==d8.power(r,3))
   def lifts(g,order):
    A,B=g;out=[]
    for U,F,_ in ext.center_candidates(qmod,A,B):
     B2,U2,F2=d8.transform_center_candidate(name,k,B,U,F)
     for Uint in d8.integral_lifts(U2):
      for tau in product(range(2),repeat=6):
       L=base.exact_lift(qs,A,B2,Uint,F2,tau)
       if base.identity(base.power(L,order)):out.append(L)
    return out
   R=lifts(r,4);S=lifts(s,2)
   sections=[(x,y) for x in R for y in S if base.identity(base.compose(base.compose(base.compose(y,x),y),x))]
   assert len(sections)==1024
   pairs=[(norm(prev.prev.prev.prev.center_free_matrix(x),n),norm(prev.prev.prev.prev.center_free_matrix(y),n)) for x,y in sections]
   # Orbit key: lexicographically minimal pair under the generated image.
   orbit_keys=set()
   for pair in pairs:
    orbit_keys.add(min(pair_action(U,pair,n) for U in G2))
   unique_pairs=set(pairs)
   orbit_sizes={}
   for pair in unique_pairs:
    key=min(pair_action(U,pair,n) for U in G2)
    orbit_sizes[key]=orbit_sizes.get(key,0)+1
   distinct=len(unique_pairs);orbits=len(orbit_keys)
   size_hist={}
   for size in orbit_sizes.values():size_hist[size]=size_hist.get(size,0)+1
   assert sum(size*count for size,count in size_hist.items())==16,(name,n,size_hist)
   print(f"{name}, k=1, mod {n}: distinct ordered matrix pairs={distinct}; Gamma(2) congruence orbits={orbits}; orbit-size histogram={size_hist}.")
   # Each actual integral Gamma(2)-orbit maps into one finite congruence orbit;
   # finite orbit count is an upper bound for the number of integral orbits
   # represented in this finite section collection.
 print("PASS: finite congruence orbit invariants computed for all 4096 matrix pairs, using determinant +1 and -1 generators.")
 print("LIMIT: finite congruence orbits are only obstructions to integral conjugacy; merging modulo 4/8 does not prove integral conjugacy or classify full Gamma(2)-orbits.")
if __name__=="__main__":main()
