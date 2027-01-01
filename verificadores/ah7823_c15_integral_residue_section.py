#!/usr/bin/env python3
"""AH.7.823-C15: explicit integral section of C0 -> C0/Gamma(2)."""
import importlib.util
from pathlib import Path
from itertools import product
base=Path(__file__).parent
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,base/file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah=load("ah752","ah7752_c15_automorphism_kernel.py")
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inv(A):
 d=det(A);assert d in (1,-1)
 return ((A[1][1]//d,-A[0][1]//d),(-A[1][0]//d,A[0][0]//d))
def mod(A):return tuple(tuple(x%2 for x in row) for row in A)
def mv(A,v):return tuple(sum(A[i][j]*v[j] for j in range(2))%2 for i in range(2))
def add(A,B):return tuple(tuple((A[i][j]+B[i][j])%2 for j in range(2)) for i in range(2))
def main():
 I=((1,0),(0,1)); R0=((1,1),(0,-1))
 assert det(R0)==-1 and mm(R0,R0)==I
 assert mod(R0)==((1,1),(0,1))
 for name in ah.MODELS:
  for k in range(1,9):
   q=ah.split_data(name,k)
   free=[q(e)[2:] for e in ((1,0,0),(0,1,0),(0,0,1))]
   nz=[v for v in free if v!=(0,0)]
   rank=0 if not nz else (1 if all((nz[0][0]*v[1]-nz[0][1]*v[0])%2==0 for v in nz) else 2)
   if rank==2:
    assert name in ("M2","M3") and k==1
    print(f"{name}, k={k}: C0=Gamma(2); residue quotient trivial; section identity.")
    continue
   w=nz[0]
   Ps=[]
   for a,b,c,d in product(range(-2,3),repeat=4):
    P=((a,b),(c,d))
    if abs(det(P))==1 and mod(P)[0][0:1]==(w[0],) and mod(P)[1][0:1]==(w[1],):
     Ps.append(P)
   assert Ps,(name,k,w)
   P=Ps[0]; Pinv=inv(P);R=mm(mm(P,R0),Pinv)
   assert det(R)==-1 and mm(R,R)==I and mv(mod(R),w)==w
   assert mod(R)!=I
   # Ann(W): four F matrices satisfying Fw=0.
   Fs=[]
   for bits in product(range(2),repeat=4):
    F=((bits[0],bits[1]),(bits[2],bits[3]))
    if mv(F,w)==(0,0):Fs.append(F)
   assert len(Fs)==4
   # Verify the eight pairs (F,U), U in {I,R}, form C2^3.
   els=[(F,U) for F in Fs for U in (I,R)]
   def mul(x,y):
    F,U=x;G,V=y
    UV=mm(U,V)
    # F_total = G + F*V (mod 2)
    FV=tuple(tuple(sum(F[i][r]*mod(V)[r][j] for r in range(2))%2 for j in range(2)) for i in range(2))
    return add(G,FV),UV
   for x in els:
    assert mul(x,x)==(((0,0),(0,0)),I)
   for x in els:
    for y in els:assert mul(x,y)==mul(y,x)
   assert len({(F,mod(U)) for F,U in els})==8
   print(f"{name}, k={k}: rank(W)=1, w={w}; P={P}; R={R}; |Ann(W)|=4; C0 residue section=C2^3.")
 print("PASS: explicit integral involution lifts the nontrivial stabilizer of each rank-one W; four F-shears give C2^2.")
 print("LIMIT: splits C0 -> C0/Gamma(2) only; does not split Aut(N_v) -> G.")
if __name__=="__main__":main()
