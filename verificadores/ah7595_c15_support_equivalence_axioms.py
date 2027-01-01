#!/usr/bin/env python3
"""AH.7.595-C15: equivalence-relation axioms for translated lifted supports."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7594_c15_support_line_translation_quotient.py"))
MODELS=base["MODELS"]; edges_fn=base["edges_fn"]
canonical_direction=base["canonical_direction"]
align=base["translation_alignment"]

def support_equivalent(A,B):
 p,q,d,_=A; p2,q2,d2,_=B
 return d==d2 and align(p,p2,d) is not None

def components(matrix):
 n=len(matrix); parent=list(range(n))
 def find(x):
  while parent[x]!=x:
   parent[x]=parent[parent[x]];x=parent[x]
  return x
 def union(a,b):
  a=find(a);b=find(b)
  if a!=b:parent[b]=a
 for i in range(n):
  for j in range(i+1,n):
   if matrix[i][j]:union(i,j)
 return [find(i) for i in range(n)]

def main():
 for name,(H,a) in MODELS.items():
  segments=[]
  for p,q in edges_fn(H):
   d=canonical_direction(tuple(q[i]-p[i] for i in range(4)))
   segments.append((p,q,d,base["line_interval"](p,q,d)))
  n=len(segments)
  R=[[False]*n for _ in range(n)]
  for i in range(n):
   R[i][i]=support_equivalent(segments[i],segments[i])
   assert R[i][i]
   for j in range(i+1,n):
    R[i][j]=support_equivalent(segments[i],segments[j])
    R[j][i]=support_equivalent(segments[j],segments[i])
  reflexive=all(R[i][i] for i in range(n))
  symmetric=all(R[i][j]==R[j][i] for i in range(n) for j in range(n))
  transitivity_failures=[]
  for i in range(n):
   for j in range(n):
    if R[i][j]:
     for k in range(n):
      if R[j][k] and not R[i][k]:
       transitivity_failures.append((i,j,k));break
     if transitivity_failures:break
   if transitivity_failures:break
  assert reflexive and symmetric and not transitivity_failures,(name,reflexive,symmetric,transitivity_failures[:1])
  labels=components(R)
  for i in range(n):
   for j in range(n):
    assert R[i][j]==(labels[i]==labels[j]),(name,i,j)
  sizes={}
  for x in labels:sizes[x]=sizes.get(x,0)+1
  print(f"{name}: {n} segments; {len(sizes)} support-equivalence classes; "
        f"class-size distribution {sorted(sizes.values())}; reflexive/symmetric/transitive PASS.")
 print("PASS: pairwise translated-support relation is an equivalence relation on each finite enumerated segment set.")
 print("Scope remains the AH.583 finite cube-segment enumeration; equivalence classes are support classes, not maximal torus edges.")

if __name__=="__main__":main()
