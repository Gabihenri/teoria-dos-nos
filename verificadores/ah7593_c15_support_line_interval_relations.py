#!/usr/bin/env python3
"""AH.7.593-C15: exact support-line and interval relations in the fundamental cube."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
align=runpy.run_path(str(ROOT/"verificadores/ah7590_c15_integer_translation_alignment.py"))
MODELS=base["MODELS"]; edges_fn=base["enumerate_cube_edges"]
primitive=align["primitive"]

def canonical_direction(v):
 d=primitive(v)
 first=next(x for x in d if x)
 return d if first>0 else tuple(-x for x in d)

def dot(x,y):return sum(Q(a)*Q(b) for a,b in zip(x,y))

def line_data(p,q):
 d=canonical_direction(tuple(q[i]-p[i] for i in range(4)))
 dd=dot(d,d)
 t0=dot(p,d)/dd;t1=dot(q,d)/dd
 lo,hi=sorted((t0,t1))
 intercept=tuple(Q(p[i])-d[i]*t0 for i in range(4))
 assert tuple(Q(q[i])-d[i]*t1 for i in range(4))==intercept
 return d,intercept,lo,hi

def relation(a,b):
 lo=max(a[0],b[0]);hi=min(a[1],b[1])
 if lo>hi:return "disjoint"
 if lo==hi:return "touch"
 if a==b:return "equal"
 if a[0]<=b[0] and b[1]<=a[1]:return "second-contained"
 if b[0]<=a[0] and a[1]<=b[1]:return "first-contained"
 return "partial-overlap"

def main():
 for name,(H,a) in MODELS.items():
  groups={}
  count=0
  for p,q in edges_fn(H):
   d,line,lo,hi=line_data(p,q)
   groups.setdefault((d,line),[]).append((lo,hi))
   count+=1
  stats={k:0 for k in ("equal","first-contained","second-contained","partial-overlap","touch","disjoint")}
  duplicate_pairs=0;overlap_pairs=0;adjacent_pairs=0
  for key,intervals in groups.items():
   intervals=sorted(intervals)
   for i in range(len(intervals)):
    for j in range(i+1,len(intervals)):
     r=relation(intervals[i],intervals[j]);stats[r]+=1
     if r=="equal":duplicate_pairs+=1
     if r in ("equal","first-contained","second-contained","partial-overlap"):overlap_pairs+=1
     if r=="touch":adjacent_pairs+=1
  print(f"{name}: {count} cube segments; {len(groups)} distinct lifted support lines; "
        f"{sum(stats.values())} same-line interval pairs; {stats}; "
        f"duplicate pairs={duplicate_pairs}; positive-overlap pairs={overlap_pairs}; endpoint-touch pairs={adjacent_pairs}.")
 print("PASS: all support-line and interval comparisons use exact rational arithmetic.")
 print("Scope: segments in the chosen fundamental cube and identical lifted support lines only.")
 print("No quotient-by-all-integer-translations, global edge identity, or maximal torus-edge classification is claimed.")

if __name__=="__main__":main()
