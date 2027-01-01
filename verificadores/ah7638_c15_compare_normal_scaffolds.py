#!/usr/bin/env python3
"""AH.7.638-C15: exact comparison of standard and P-transported normal scaffolds."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
models=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))["MODELS"]
H2=models["M2"][0]; H3=models["M3"][0]
P=((1,0,0,1),(-3,1,-2,0),(-3,0,-1,-2),(0,0,0,1))
P=tuple(tuple(Q(x) for x in row) for row in P)

def inverse(A):
 M=[list(A[i])+[Q(int(i==j)) for j in range(4)] for i in range(4)]
 for c in range(4):
  pivot=next(r for r in range(c,4) if M[r][c])
  M[c],M[pivot]=M[pivot],M[c]
  z=M[c][c];M[c]=[x/z for x in M[c]]
  for r in range(4):
   if r!=c:
    z=M[r][c];M[r]=[M[r][j]-z*M[c][j] for j in range(8)]
 return tuple(tuple(row[4:]) for row in M)
def mv(A,v):return tuple(sum(A[i][j]*Q(v[j]) for j in range(4)) for i in range(4))
def canon(v):
 v=tuple(Q(x) for x in v); w=tuple(-x for x in v)
 return min(v,w)

def main():
 Pinv=inverse(P)
 PTinv=tuple(tuple(Pinv[j][i] for j in range(4)) for i in range(4))
 axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
 source=axes+tuple(tuple(r) for r in H2)
 standard=axes+tuple(tuple(r) for r in H3)
 transported={canon(mv(PTinv,n)) for n in source}
 target={canon(n) for n in standard}
 common=transported & target
 only_transported=transported-target
 only_standard=target-transported
 print("det(P) = -1")
 print("P^-T =")
 for row in PTinv: print(tuple(int(x) for x in row))
 print("Unique unoriented transported normal directions:",len(transported))
 print("Unique unoriented standard M3 normal directions:",len(target))
 print("Common directions:",len(common))
 print("Transported-only directions:",len(only_transported))
 print("Standard-M3-only directions:",len(only_standard))
 print("COMMON:")
 for n in sorted(common): print(tuple(int(x) for x in n))
 print("TRANSPORTED ONLY:")
 for n in sorted(only_transported): print(tuple(int(x) for x in n))
 print("STANDARD M3 ONLY:")
 for n in sorted(only_standard): print(tuple(int(x) for x in n))
 assert len(transported)==6 and len(target)==6 and len(common)==1
 assert len(only_transported)==5 and len(only_standard)==5
 print("PASS: exact normal-direction comparison; the two scaffolds share exactly one unoriented direction.")
 print("Limit: direction-set comparison only; level offsets, clipped strata, face posets and global topology are not inferred.")
if __name__=="__main__": main()
