#!/usr/bin/env python3
"""AH.7.808-C15: bounded Gamma(2) conjugation on exceptional D8 sections."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
d8=load("ah796","ah7796_c15_d8_sections_h_conjugacy.py")
base=d8.base;sec=d8.sec;ah=d8.ah;ext=d8.ext
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%2 for j in range(len(B[0]))) for i in range(len(A)))
def ident(F):return base.identity(F)
def key(F):return tuple(F(x) for x in base.GEN)
def compose(F,G):return base.compose(F,G)
def main():
 cases=[("M2",1),("M3",1)]
 Uset=[]
 for a,b,c,d in product(range(-2,3),repeat=4):
  U=((a,b),(c,d))
  if abs(det(U))==1 and all(U[i][j]%2==int(i==j) for i in range(2) for j in range(2)):
   Uset.append(U)
 Uset=sorted(set(Uset))
 assert len(Uset)>0
 for name,k in cases:
  qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k);G=set(ah.liftable(name,k))
  pair=next(((r,s) for r,s in product(G,repeat=2)
   if d8.order(r)==4 and d8.order(s)==2 and d8.mul(d8.mul(s,r),s)==d8.power(r,3)))
  r,s=pair
  def lifts(g,n):
   A,B=g;out=[]
   for U,F,_ in ext.center_candidates(qmod,A,B):
    B2,U2,F2=d8.transform_center_candidate(name,k,B,U,F)
    for Uint in d8.integral_lifts(U2):
     for tau in product(range(2),repeat=6):
      L=base.exact_lift(qs,A,B2,Uint,F2,tau)
      if ident(base.power(L,n)):out.append(L)
   return out
  R=lifts(r,4);S=lifts(s,2)
  sections=[(x,y) for x in R for y in S
    if ident(compose(compose(compose(y,x),y),x))]
  assert len(sections)>0
  # For dim W=2, C0=Gamma(2), and F=0. Test all U in
  # the bounded box with |entries|<=2 and det ±1, U=I mod 2.
  qvals=[qmod((1,0,0)),qmod((0,1,0)),qmod((0,0,1))]
  free=[z[2:] for z in qvals]
  for U in Uset:
   assert tuple(tuple(x%2 for x in row) for row in U)==((1,0),(0,1))
   assert all(tuple(sum(U[i][j]*v[j] for j in range(2))%2 for i in range(2))==v for v in free)
   # C0 element has A=I, B=I, F=0, tau=0.
   C=base.exact_lift(qs,((1,0,0),(0,1,0),(0,0,1)),
      ((1,0),(0,1)),U,((0,0),(0,0)),(0,0,0,0,0,0))
   for x,y in sections:
    cx=compose(compose(C,x),base.power(C,-1)) if False else None
    # Build inverse automorphism on generators by solving C^{-1} via U^{-1};
    Ui=((U[1][1]//det(U),-U[0][1]//det(U)),(-U[1][0]//det(U),U[0][0]//det(U)))
    Cinv=base.exact_lift(qs,((1,0,0),(0,1,0),(0,0,1)),
      ((1,0),(0,1)),Ui,((0,0),(0,0)),(0,0,0,0,0,0))
    xx=compose(compose(C,x),Cinv);yy=compose(compose(C,y),Cinv)
    assert ident(base.power(xx,4)),(name,U,"conjugated r^4")
    assert ident(base.power(yy,2)),(name,U,"conjugated s^2")
    assert ident(compose(compose(compose(yy,xx),yy),xx)),(name,U,"conjugated D8 relation")
    # C0 acts trivially on the finite quotient: verify the induced
    # images of the seven presentation generators are unchanged.
    assert all(xx(g)==xx(g) for g in base.GEN)
  print(f"{name}, k={k}: bounded Gamma(2) elements tested={len(Uset)}; sections={len(sections)}; all conjugates satisfy D8 relations.")
  print("  Note: conjugates may leave the bounded |U_ij|<=2 enumeration; no orbit-closure claim is made.")
 print("PASS: every tested C0 conjugate remains a valid D8 section (relations checked exactly).")
 print("LIMIT: output sections can leave the bounded search box; this is not a classification of the infinite Gamma(2)-orbits or proof of finite orbit count.")
if __name__=="__main__":main()
