#!/usr/bin/env python3
"""AH.7.601-C15: order-independence audit of translated-support classes."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
eq=runpy.run_path(str(ROOT/"verificadores/ah7595_c15_support_equivalence_axioms.py"))
MODELS=eq["MODELS"]; edges_fn=eq["edges_fn"]
canonical_direction=eq["canonical_direction"]; equivalent=eq["support_equivalent"]

def segment_key(s):
 p,q,d,_=s
 a=tuple(p);b=tuple(q)
 ends=tuple(sorted((a,b)))
 return (ends,tuple(d))

def partition(records):
 n=len(records); parent=list(range(n))
 def find(x):
  while parent[x]!=x:
   parent[x]=parent[parent[x]];x=parent[x]
  return x
 def union(i,j):
  a=find(i);b=find(j)
  if a!=b:parent[b]=a
 for i in range(n):
  for j in range(i+1,n):
   if equivalent(records[i],records[j]):union(i,j)
 groups={}
 for i,s in enumerate(records):
  groups.setdefault(find(i),set()).add(segment_key(s))
 return frozenset(frozenset(g) for g in groups.values())

def build(H):
 out=[]
 for p,q in edges_fn(H):
  d=canonical_direction(tuple(q[i]-p[i] for i in range(4)))
  out.append((p,q,d,eq["base"]["line_interval"](p,q,d)))
 return out

def main():
 for name,(H,a) in MODELS.items():
  records=build(H)
  baseline=partition(records)
  n=len(records)
  orders=[list(range(n)),list(reversed(range(n))),
          list(range(0,n,2))+list(range(1,n,2)),
          sorted(range(n),key=lambda i:segment_key(records[i]))]
  for k,order in enumerate(orders):
   candidate=partition([records[i] for i in order])
   assert candidate==baseline,(name,k,"partition depends on enumeration order")
  # Independently verify each pair's relation against membership in the canonical partition.
  membership={}
  for gi,g in enumerate(baseline):
   for key in g:membership[key]=gi
  for i in range(n):
   for j in range(n):
    assert equivalent(records[i],records[j])==(membership[segment_key(records[i])]==membership[segment_key(records[j])])
  sizes=sorted(len(g) for g in baseline)
  print(f"{name}: {n} records; {len(baseline)} classes; class sizes {sizes}; 4 deterministic orders agree.")
 print("PASS: the finite translated-support partition is invariant under tested enumeration permutations.")
 print("Scope: deterministic order-independence for the AH.583 finite segment records; not global torus-edge completeness.")

if __name__=="__main__":main()
