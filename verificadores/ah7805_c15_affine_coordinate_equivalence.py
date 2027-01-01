#!/usr/bin/env python3
"""AH.7.805-C15: construct an affine GL(6,2)xGL(6,2) equivalence of twist fibers."""
import importlib.util
from pathlib import Path
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah803=load("ah803","ah7803_c15_compare_affine_twist_fibers.py")
def xor(a,b):return tuple(x^y for x,y in zip(a,b))
Z6=(0,)*6
def span(basis):
 out={Z6}
 for v in basis:
  out|={xor(x,v) for x in list(out)}
 return out
def basis_of(S):
 b=[];W={Z6}
 for v in sorted(S):
  if v not in W:
   b.append(v);W=span(b)
 return b
def split(v):return v[:6],v[6:]
def kernel(V,side):
 return {x if side==0 else y for x,y in (split(v) for v in V) if (y==Z6 if side==0 else x==Z6)}
def choose_complement_pairs(V,Kr,Ks):
 bk=basis_of(Kr);bs=basis_of(Ks);wx=span(bk);wy=span(bs);pairs=[]
 for v in sorted(V):
  x,y=split(v)
  if x not in wx and y not in wy:
   pairs.append((x,y));wx=span(bk+[p[0] for p in pairs]);wy=span(bs+[p[1] for p in pairs])
   if len(pairs)==3:break
 assert len(pairs)==3
 assert len(wx)==len(wy)==64
 return bk,bs,pairs
def linmap(source,target,x):
 out=Z6
 for bit,s in enumerate(source):
  if x[bit] if False else False: pass
 # solve coordinates by exhaustive span representation (64 vectors only)
 cur=Z6;found=None
 for mask in range(64):
  v=Z6
  for i in range(6):
   if (mask>>i)&1:v=xor(v,source[i])
  if v==x:found=mask;break
 assert found is not None
 for i in range(6):
  if (found>>i)&1:out=xor(out,target[i])
 return out
def main():
 A=ah803.solution_set("M2");B=ah803.solution_set("M3")
 oA=min(A);oB=min(B)
 VA={xor(v,oA) for v in A};VB={xor(v,oB) for v in B}
 KrA=kernel(VA,0);KsA=kernel(VA,1)
 KrB=kernel(VB,0);KsB=kernel(VB,1)
 assert len(KrA)==len(KsA)==len(KrB)==len(KsB)==8
 ar,as_,pa=choose_complement_pairs(VA,KrA,KsA)
 br,bs,pb=choose_complement_pairs(VB,KrB,KsB)
 srcR=ar+[p[0] for p in pa];dstR=br+[p[0] for p in pb]
 srcS=as_+[p[1] for p in pa];dstS=bs+[p[1] for p in pb]
 assert len(basis_of(span(srcR)))==6 and len(basis_of(span(srcS)))==6
 assert len(basis_of(span(dstR)))==6 and len(basis_of(span(dstS)))==6
 def F(x):return linmap(srcR,dstR,x)
 def G(y):return linmap(srcS,dstS,y)
 mapped={(F(x),G(y)) for x,y in map(split,VA)}
 assert mapped=={split(v) for v in VB}
 deltaR=xor(oB[:6],F(oA[:6]));deltaS=xor(oB[6:],G(oA[6:]))
 mapped_aff={(xor(F(x),deltaR),xor(G(y),deltaS)) for x,y in map(split,A)}
 assert mapped_aff=={split(v) for v in B}
 print("kernel dimensions: dim K_r=dim K_s=3 for both models.")
 print("constructed invertible F,G in GL(6,2) with (F x,G y)(V_M2)=V_M3.")
 print(f"affine translations: delta_r={deltaR}, delta_s={deltaS}.")
 print("PASS: the two 512-point affine fibers are equivalent under independent GL(6,2) coordinate changes.")
 print("LIMIT: this is an abstract coordinate equivalence; it is not shown to arise from admissible group automorphisms or a topological equivalence.")
if __name__=="__main__":main()
