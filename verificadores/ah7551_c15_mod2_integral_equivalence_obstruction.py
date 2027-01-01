#!/usr/bin/env python3
"""AH.7.551-C15: exact mod-2 obstruction/witness test for integral equivalence."""
import importlib.util
from itertools import product
from pathlib import Path
spec=importlib.util.spec_from_file_location("base","verificadores/ah7529_c15_class2_central_lift_constraints.py")
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)

def matmul(A,B,p):
    return [[sum(A[i][k]*B[k][j] for k in range(4))%p for j in range(4)] for i in range(4)]
def det4(A,p):
    # Exact determinant over integers, reduced modulo p.
    import sympy as sp
    return int(sp.Matrix(A).det())%p
def system(H1,H2,a1,a2,p):
    # Construct coefficient matrix for P H1-H2 P=0 and P a1-a2=0.
    rows=[];rhs=[]
    for i in range(4):
      for j in range(4):
        row=[0]*16
        for k in range(4):
          row[4*i+k]+=H1[k][j]
          row[4*k+j]-=H2[i][k]
        rows.append([x%p for x in row]);rhs.append(0)
    for i in range(4):
      row=[0]*16
      for j in range(4):row[4*i+j]=a1[j]
      rows.append([x%p for x in row]);rhs.append(a2[i]%p)
    return rows,rhs
def solve(rows,rhs,p):
    A=[row[:]+[b%p] for row,b in zip(rows,rhs)]
    r=0;piv=[]
    for c in range(16):
      q=next((i for i in range(r,len(A)) if A[i][c]%p),None)
      if q is None:continue
      A[r],A[q]=A[q],A[r]
      inv=pow(A[r][c],-1,p);A[r]=[(x*inv)%p for x in A[r]]
      for i in range(len(A)):
        if i!=r and A[i][c]:
          t=A[i][c];A[i]=[(A[i][j]-t*A[r][j])%p for j in range(17)]
      piv.append(c);r+=1
    if any(all(A[i][j]%p==0 for j in range(16)) and A[i][16]%p for i in range(r,len(A))):
      return [],len(piv)
    free=[j for j in range(16) if j not in piv]
    witnesses=[]
    for vals in product(range(p),repeat=len(free)):
      x=[0]*16
      for j,v in zip(free,vals):x[j]=v
      for i,j in enumerate(piv):x[j]=(A[i][16]-sum(A[i][k]*x[k] for k in free))%p
      P=[x[0:4],x[4:8],x[8:12],x[12:16]]
      if det4(P,p):witnesses.append((P,det4(P,p)))
    return witnesses,len(piv)
def main():
    names=list(base.MODELS)
    for ii in range(len(names)):
      for jj in range(ii+1,len(names)):
        n1,n2=names[ii],names[jj]
        d1,d2=base.MODELS[n1],base.MODELS[n2]
        H1,H2=d1["H"],d2["H"];a1,a2=d1["a"],d2["a"]
        rows,rhs=system(H1,H2,a1,a2,2)
        witnesses,rank=solve(rows,rhs,2)
        dim=16-rank
        print(n1,n2,"mod-2 intertwiner-space dimension =",dim)
        print(n1,n2,"invertible mod-2 witnesses =",len(witnesses))
        if witnesses:
          print(n1,n2,"example mod-2 witness =",witnesses[0][0],"det mod 2 =",witnesses[0][1])
          print("INCONCLUSIVE for integral equivalence: a mod-2 witness need not lift to GL(4,Z).")
        else:
          print("OBSTRUCTION: no invertible mod-2 intertwiner exists.")
          print("Therefore no P in GL(4,Z) can satisfy P H1=H2 P and P a1=a2.")
    print("PASS: exhaustive exact enumeration of the finite mod-2 intertwiner spaces.")
    print("Scope: equivalence of pairs (H,a) under integral unimodular conjugacy only.")
if __name__=="__main__":main()
