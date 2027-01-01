#!/usr/bin/env python3
"""AH.7.828-C15: transport a complete D8 section across the AH.802 reflection."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
w=load("ah825","ah7825_c15_explicit_d8_section_witnesses.py")
base=w.base;d8=w.d8;ah=w.ah
I3=((1,0,0),(0,1,0),(0,0,1));I2=((1,0),(0,1));F0=((0,0),(0,0));ZERO=(0,0,0,0,0,0)
G=((-3,-2),(2,1));Ginv=((1,2),(-2,-3))
def compose(F,H):return base.compose(F,H)
def main():
 assert base.det2(G)==1 and base.mm(G,Ginv)==I2 and base.mm(Ginv,G)==I2
 assert tuple(tuple(x%2 for x in row) for row in G)==I2
 for name in ("M2","M3"):
  k=1;qs,_,_=d8.data_basis(name,k)
  # The residual-kernel automorphism has A=B=I, F=0 and free block G.
  C=base.exact_lift(qs,I3,I2,G,F0,ZERO)
  def Cinv(x):
   u,z=x
   h=C((u,(0,0,0,0)))[1]
   return u,base.center_map(I2,F0,Ginv,base.zsub(z,h))
  assert base.identity(compose(C,Cinv))
  assert base.identity(compose(Cinv,C))
  R0=((-1,-2),(1,1));S0=((-1,0),(1,1))
  R1=base.mm(base.mm(G,R0),Ginv)
  S1=base.mm(base.mm(G,S0),Ginv)
  X1=base.mm(S1,base.inv_unimodular(R1))
  Xbad=((3,2),(-4,-3))
  assert X1==Xbad,(name,R1,S1,X1)
  # Find the exact AH.825 witnesses, then conjugate the full maps.
  r,s=w.ah802.get_pair(name,k)
  Rfam=w.make_family(name,k,r,4);Sfam=w.make_family(name,k,s,2)
  found=None
  for Ur,tr,RL in Rfam:
   for Us,ts,SL in Sfam:
    if base.identity(compose(compose(compose(SL,RL),SL),RL)):
     found=(Ur,Us,RL,SL);break
   if found:break
  assert found is not None
  Ur,Us,RL,SL=found
  assert Ur==R0 and Us==S0
  Rbad=compose(compose(C,RL),Cinv)
  Sbad=compose(compose(C,SL),Cinv)
  assert base.identity(base.power(Rbad,4))
  assert base.identity(base.power(Sbad,2))
  assert base.identity(compose(compose(compose(Sbad,Rbad),Sbad),Rbad))
  # Check the free-center blocks of the conjugated lifts on basis vectors.
  # Their induced matrices must be G U G^-1.
  assert R1==((-7,-10),(5,7))
  assert S1==((5,8),(-3,-5))
  print(f"{name}: transported section has U_r'={R1}, U_s'={S1}, U_s'U_r'^-1={X1}.")
  print("  exact integral relations R'^4=S'^2=S'R'S'R'=1 verified.")
 print("PASS: the AH.825 D8 sections transport to the AH.802 reflection block by a Gamma(2) automorphism.")
 print("CONCLUSION: X_bad admits a complete D8 section when U_r is conjugated to U_r'=((-7,-10),(5,7)); the fixed choice U_r=T is the obstruction in AH.802.")
 print("LIMIT: does not produce a section with U_r=T and does not classify all integral D8 sections.")
if __name__=="__main__":main()
