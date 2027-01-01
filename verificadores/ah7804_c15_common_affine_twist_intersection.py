#!/usr/bin/env python3
"""AH.7.804-C15: explicit basis and equations for common affine twist fiber."""
import importlib.util
from pathlib import Path
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah803=load("ah803","ah7803_c15_compare_affine_twist_fibers.py")
def xor(a,b):return tuple(x^y for x,y in zip(a,b))
def rref(rows,n=12):
 a=[list(r) for r in rows];piv=[];i=0
 for j in range(n):
  q=next((q for q in range(i,len(a)) if a[q][j]),None)
  if q is None:continue
  a[i],a[q]=a[q],a[i]
  for q in range(len(a)):
   if q!=i and a[q][j]:
    a[q]=[x^y for x,y in zip(a[q],a[i])]
  piv.append(j);i+=1
  if i==len(a):break
 return [tuple(r) for r in a[:i]],piv
def basis_of(V):
 b=[];span={(0,)*12}
 for v in sorted(V):
  if v not in span:
   b.append(v);span.update(xor(x,v) for x in list(span))
 return b
def annihilator(V):
 b,piv=rref(V)
 free=[j for j in range(12) if j not in piv]
 out=[]
 for j in free:
  x=[0]*12;x[j]=1
  for row,p in zip(b,piv):x[p]=row[j]
  out.append(tuple(x))
 return out
def main():
 A=ah803.solution_set("M2");B=ah803.solution_set("M3")
 oa=min(A);ob=min(B)
 VA={xor(x,oa) for x in A};VB={xor(x,ob) for x in B}
 W=VA&VB
 assert len(W)==64
 bw=basis_of(W);assert len(bw)==6
 # Common affine intersection has representative c, with direction W.
 C=A&B;c=min(C)
 # Verify c+W exactly C.
 assert {xor(c,w) for w in W}==C
 # Compute equations for W (annihilator) and each model's direction.
 eq=annihilator(W);assert len(eq)==6
 # Equation values for common affine coset: l.x=l.c.
 rhs=tuple(sum(a*b for a,b in zip(l,c))%2 for l in eq)
 print(f"common affine intersection representative c={c}")
 print("basis of common direction W=V_M2 intersection V_M3:")
 for v in bw:print(" ",v)
 print("six independent linear equations l·x = rhs over F2:")
 for l,z in zip(eq,rhs):print(" ",l,"=",z)
 print("PASS: W dimension 6 and the common affine fiber is exactly c+W.")
 print("LIMIT: equations depend on the AH.802 twist coordinate conventions.")
if __name__=="__main__":main()
