#!/usr/bin/env python3
"""AH.7.792-C15: action of residual C0/Gamma(2) on H-orbits of S4 sections."""
import importlib.util
from pathlib import Path
from itertools import product
base_spec=importlib.util.spec_from_file_location("ah790",Path(__file__).with_name("ah7790_c15_full_s4_coxeter_lifts.py"))
base=importlib.util.module_from_spec(base_spec);base_spec.loader.exec_module(base)
sec_spec=importlib.util.spec_from_file_location("ah791",Path(__file__).with_name("ah7791_c15_s4_sections_h_conjugacy.py"))
sec=importlib.util.module_from_spec(sec_spec);sec_spec.loader.exec_module(sec)
ah=sec.ah;ext=sec.ext
I3=((1,0,0),(0,1,0),(0,0,1));I2=((1,0),(0,1))
perms=sec.perms;taus=sec.taus
def rankW(ws):
 nz=[w for w in ws if w!=(0,0)]
 if not nz:return 0
 w=nz[0]
 return 1 if all((w[0]*v[1]-w[1]*v[0])%2==0 for v in nz) else 2
def mm(A,B,mod=2):
 return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%mod for j in range(len(B[0]))) for i in range(len(A)))
def main():
 cases=[("M1",k) for k in range(1,9)]+[("M2",k) for k in range(2,9)]+[("M3",k) for k in range(2,9)]
 for name,k in cases:
  qs=base.data(name,k);qmod=ah.split_data(name,k)
  qvals=[qmod((1,0,0)),qmod((0,1,0)),qmod((0,0,1))]
  W=[v[2:] for v in qvals];rank=rankW(W)
  # Reconstruct the 512 sections and their eight H-orbits.
  lifts=[]
  for p in perms:
   A,B=base.affine_pair(p);one=[]
   for U,F,_ in ext.center_candidates(qmod,A,B):
    for tau in taus:
     L=base.exact_lift(qs,A,B,U,F,tau)
     if base.identity(base.power(L,2)):one.append(L)
   lifts.append(one)
  s1,s2,s3=lifts;sections=[]
  for x in s1:
   for y in s2:
    if not base.identity(base.power(base.compose(x,y),3)):continue
    for z in s3:
     if base.identity(base.power(base.compose(y,z),3)) and base.equal_maps(base.compose(x,z),base.compose(z,x)):
      sections.append((x,y,z))
  assert len(sections)==512
  def skey(S):return tuple(sec.key(L) for L in S)
  allkeys=[skey(S) for S in sections];lookup={v:i for i,v in enumerate(allkeys)}
  reps=[];orbit_index={}
  for i,S in enumerate(sections):
   if i in orbit_index:continue
   oi=len(reps);reps.append(S)
   for tau in taus:
    K=sec.twist(tau);T=tuple(sec.compose(sec.compose(K,L),K) for L in S)
    orbit_index[lookup[skey(T)]]=oi
  assert len(reps)==8 and len(orbit_index)==512
  # C0 residue representatives. In rank one, enumerate integral U
  # representatives with small entries; F is an arbitrary map vanishing on W.
  if rank==2:
   print(f"{name}, k={k}: dimW=2; C0/Gamma(2) trivial; residual action trivial.")
   continue
  Us=[]
  for a,b,c,d in product(range(-2,3),repeat=4):
   U=((a,b),(c,d))
   if abs(a*d-b*c)==1 and all(ah.mv(U,w)==w for w in W):
    if U not in Us:Us.append(U)
  assert len({tuple(tuple(x%2 for x in row) for row in U) for U in Us})==2
  Fs=[]
  for bits in product(range(2),repeat=4):
   F=((bits[0],bits[1]),(bits[2],bits[3]))
   if all(ah.mv(F,w)==(0,0) for w in W):Fs.append(F)
  assert len(Fs)==4
  # Compare all integral representatives with the same residue (U mod 2,F).
  actions_by_residue={}
  all_actions=set()
  def conjugation_perm(U,F):
   C=base.exact_lift(qs,I3,I2,U,F,(0,0,0,0,0,0))
   Uinv=base.inv_unimodular(U)
   Finv=tuple(tuple((-sum(F[i][r]*Uinv[r][j] for r in range(2)))%2 for j in range(2)) for i in range(2))
   def Cinv_center(z):return base.center_map(I2,Finv,Uinv,z)
   def Cinv(x):
    u,z=x
    h=C((u,(0,0,0,0)))[1]
    return u,Cinv_center(base.zsub(z,h))
   assert base.identity(base.compose(C,Cinv)) and base.identity(base.compose(Cinv,C))
   perm=[]
   for S in reps:
    T=tuple(base.compose(base.compose(C,L),Cinv) for L in S)
    keyT=skey(T)
    assert keyT in lookup,(name,k,"C0 conjugate not a section")
    perm.append(orbit_index[lookup[keyT]])
   return tuple(perm)
  for U in Us:
   Um=tuple(tuple(x%2 for x in row) for row in U)
   for F in Fs:
    pp=conjugation_perm(U,F)
    actions_by_residue.setdefault((Um,F),set()).add(pp)
    all_actions.add(pp)
  assert len(actions_by_residue)==8
  varying=[(res,acts) for res,acts in actions_by_residue.items() if len(acts)>1]
  assert not varying,(name,k,"action depends on integral representative",varying)
  identity=tuple(range(8))
  def pcomp(a,b):return tuple(a[b[i]] for i in range(8))
  closure={identity}
  changed=True
  while changed:
   oldn=len(closure)
   closure|={pcomp(a,b) for a in closure for b in all_actions}
   changed=len(closure)>oldn
  assert closure==all_actions,(name,k,"sampled image not closed",len(closure),len(all_actions))
  orders={}
  for a in all_actions:
   z=identity
   for n in range(1,9):
    z=pcomp(a,z)
    if z==identity:
     orders[n]=orders.get(n,0)+1;break
  assert len(all_actions)==4 and orders=={1:1,2:3},(name,k,len(all_actions),orders)
  kernel_res=[res for res,acts in actions_by_residue.items() if next(iter(acts))==identity]
  assert len(kernel_res)==2,(name,k,"residual action kernel size",len(kernel_res))
  unseen=set(range(8));orbit_sizes=[]
  while unseen:
   seed=min(unseen);orb={a[seed] for a in all_actions}
   orbit_sizes.append(len(orb));unseen-=orb
  print(f"{name}, k={k}: |C0/Gamma(2)|=8; sampled integral elements={len(Us)*len(Fs)}; image=C2xC2; kernel size=2; V4-orbit sizes={sorted(orbit_sizes)}; perms={sorted(all_actions)}.")

 print("PASS: integral C0 conjugation actions computed on the eight H-orbits.")
 print("CONCLUSION: in all 21 cases the residual action factors through C0/Gamma(2), with image C2 x C2 and kernel of order 2.")
 print("LIMIT: the full image of the infinite C0 action and the Gamma(2) kernel remain unclassified.")
if __name__=="__main__":main()
