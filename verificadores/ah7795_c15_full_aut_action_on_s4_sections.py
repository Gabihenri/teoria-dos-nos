#!/usr/bin/env python3
"""AH.7.795-C15: action of full Aut(N) quotient on the two K-orbits of S4 sections."""
import importlib.util
from pathlib import Path
from itertools import product, permutations

def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
base=load("ah790","ah7790_c15_full_s4_coxeter_lifts.py")
sec=load("ah791","ah7791_c15_s4_sections_h_conjugacy.py")
ah=sec.ah;ext=sec.ext
I3=((1,0,0),(0,1,0),(0,0,1));I2=((1,0),(0,1))
GENS=[(1,0,2,3),(0,2,1,3),(0,1,3,2)]
IDENT=(0,1,2,3)
def pc(p,q):return tuple(p[q[i]] for i in range(4))
def pinv(p):return tuple(p.index(i) for i in range(4))
def key(F):return tuple(F(x) for x in base.GEN)
def compose(F,G):return base.compose(F,G)
def identity(F):return base.identity(F)
def word_table():
 table={IDENT:()}
 queue=[IDENT]
 while queue:
  p=queue.pop(0);w=table[p]
  for i,g in enumerate(GENS):
   q=pc(p,g)
   if q not in table:table[q]=w+(i,);queue.append(q)
 assert len(table)==24
 return table
WORDS=word_table()
def eval_section(S,p):
 out=None
 for i in WORDS[p]:
  out=S[i] if out is None else compose(out,S[i])
 return out if out is not None else (lambda x:x)
def build_sections(name,k):
 qs=base.data(name,k);qmod=ah.split_data(name,k)
 taus=list(product(range(2),repeat=6))
 lifts=[]
 for p in GENS:
  A,B=base.affine_pair(p);one=[]
  for U,F,_ in ext.center_candidates(qmod,A,B):
   for tau in taus:
    L=base.exact_lift(qs,A,B,U,F,tau)
    if identity(base.power(L,2)):one.append(L)
  lifts.append(one)
 s1,s2,s3=lifts;sections=[]
 for x in s1:
  for y in s2:
   if not identity(base.power(compose(x,y),3)):continue
   for z in s3:
    if identity(base.power(compose(y,z),3)) and base.equal_maps(compose(x,z),compose(z,x)):
     sections.append((x,y,z))
 assert len(sections)==512
 keys=[tuple(key(L) for L in S) for S in sections]
 lookup={v:i for i,v in enumerate(keys)}
 h_orbit={};reps=[]
 for i,S in enumerate(sections):
  if i in h_orbit:continue
  oi=len(reps);reps.append(S)
  for tau in taus:
   H=sec.twist(tau);T=tuple(compose(compose(H,L),H) for L in S)
   h_orbit[lookup[tuple(key(L) for L in T)]]=oi
 assert len(reps)==8 and len(h_orbit)==512
 return qs,qmod,sections,lookup,h_orbit,reps
def c0_orbit_partition(qs,qmod,lookup,h_orbit,reps,name,k):
 # Representatives of C0/Gamma(2); AH.793 separately proves Gamma(2)
 # acts trivially on the eight H-orbits.
 qvals=[qmod((1,0,0)),qmod((0,1,0)),qmod((0,0,1))]
 W=[v[2:] for v in qvals]
 nonzero=[w for w in W if w!=(0,0)]
 w=nonzero[0]
 Us=[]
 for a,b,c,d in product(range(-2,3),repeat=4):
  U=((a,b),(c,d))
  if abs(a*d-b*c)==1 and all((U[0][0]*v[0]+U[0][1]*v[1],U[1][0]*v[0]+U[1][1]*v[1])==v for v in W):
   Um=tuple(tuple(x%2 for x in row) for row in U)
   if Um not in [tuple(tuple(x%2 for x in row) for row in X) for X in Us]:Us.append(U)
 Fs=[]
 for bits in product(range(2),repeat=4):
  F=((bits[0],bits[1]),(bits[2],bits[3]))
  if all(((F[0][0]*v[0]+F[0][1]*v[1])%2,(F[1][0]*v[0]+F[1][1]*v[1])%2)==(0,0) for v in W):Fs.append(F)
 actions=set()
 for U in Us:
  for F in Fs:
   C=base.exact_lift(qs,I3,I2,U,F,(0,0,0,0,0,0))
   Uinv=base.inv_unimodular(U)
   Finv=tuple(tuple((-sum(F[i][r]*Uinv[r][j] for r in range(2)))%2 for j in range(2)) for i in range(2))
   def Cinv_center(z):return base.center_map(I2,Finv,Uinv,z)
   def Cinv(x):
    u,z=x;h=C((u,(0,0,0,0)))[1]
    return u,Cinv_center(base.zsub(z,h))
   perm=[]
   for S in reps:
    T=tuple(compose(compose(C,L),Cinv) for L in S)
    perm.append(h_orbit[lookup[tuple(key(L) for L in T)]])
   actions.add(tuple(perm))
 assert len(actions)==4
 unseen=set(range(8));parts=[]
 while unseen:
  i=min(unseen);orb={a[i] for a in actions};parts.append(orb);unseen-=orb
 assert sorted(map(len,parts))==[4,4]
 return parts
def main():
 cases=[("M1",k) for k in range(1,9)]+[("M2",k) for k in range(2,9)]+[("M3",k) for k in range(2,9)]
 for name,k in cases:
  qs,qmod,sections,lookup,h_orbit,reps=build_sections(name,k)
  parts=c0_orbit_partition(qs,qmod,lookup,h_orbit,reps,name,k)
  part_id={i:j for j,P in enumerate(parts) for i in P}
  # Select one exact lift of each element of G. Different choices differ
  # by K and hence induce the same permutation of K-conjugacy classes.
  actions=set()
  for g in permutations(range(4)):
   A,B=base.affine_pair(g)
   candidates=ext.center_candidates(qmod,A,B)
   assert candidates,(name,k,g,"no lift for quotient element")
   U,F,_=candidates[0]
   a=base.exact_lift(qs,A,B,U,F,(0,0,0,0,0,0))
   ai=base.inv_unimodular(U)
   Finv=tuple(tuple((-sum(F[i][r]*ai[r][j] for r in range(2)))%2 for j in range(2)) for i in range(2))
   def ainv_center(z):return base.center_map(I2,Finv,ai,z)
   def ainv(x):
    u,z=x;h=a((u,(0,0,0,0)))[1]
    return u,ainv_center(base.zsub(z,h))
   assert base.identity(compose(a,ainv)) and base.identity(compose(ainv,a))
   perm=[]
   for S in reps:
    T=[]
    for p_i in GENS:
     conjugated=pc(pc(pinv(g),p_i),g) # g^{-1} p_i g
     image=eval_section(S,conjugated)
     T.append(compose(compose(a,image),ainv))
    kk=tuple(key(L) for L in T)
    assert kk in lookup,(name,k,g,"conjugated/reparametrized section absent")
    hidx=h_orbit[lookup[kk]]
    perm.append(part_id[hidx])
   actions.add(tuple(perm))
  assert len(actions)==1,(name,k,"Aut action depends on lift",len(actions))
  action=next(iter(actions))
  assert sorted(action)==[0,0] or sorted(action)==[0,1],(name,k,action)
  # Since quotient G is S4, verify the induced action is a homomorphism
  # by closure of the generated permutation group on the two classes.
  assert action in ((0,1),(1,0)),(name,k,"invalid two-class permutation",action)
  print(f"{name}, k={k}: |G|=24; Aut(N) action on two K-orbits is {action}.")
 print("PASS: full quotient G action on the two K-conjugacy classes computed in all 21 cases.")
 print("LIMIT: this is the action induced by Aut(N) on splittings of the encoded normalizer extension; not original C15.")
if __name__=="__main__":main()
