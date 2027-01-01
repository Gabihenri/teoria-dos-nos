#!/usr/bin/env python3
"""AH.7.608-C15: affine invariance of boundary-gluing adjacency with incidence slots."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
mod=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
MODELS=mod["MODELS"]; enumerate_edges=mod["enumerate_cube_edges"]
torus=mod["torus_point"]; affine=mod["affine"]

def sub(p,q):return tuple(p[i]-q[i] for i in range(4))
def primitive(v):
 from math import gcd
 from functools import reduce
 nums=[int(x) for x in v]
 g=reduce(gcd,(abs(x) for x in nums if x),0)
 if not g:return tuple(nums)
 w=tuple(x//g for x in nums)
 first=next(x for x in w if x)
 return tuple(-x for x in w) if first<0 else w
def boundary(p):return any(x==0 or x==1 for x in p)
def sig(p,q):
 v=sub(q,p); rv=tuple(-x for x in v)
 return (tuple(sorted((torus(p),torus(q)))),primitive(v),min(v,rv))
def make_records(H):
 return [(i,p,q,sub(q,p)) for i,(p,q) in enumerate(enumerate_edges(H))]
def adjacency(records):
 out=set()
 for ii,p,q,v in records:
  for jj,r,s,w in records:
   if jj<=ii or primitive(v)!=primitive(w):continue
   for x,xslot in ((p,0),(q,1)):
    for y,yslot in ((r,0),(s,1)):
     if torus(x)==torus(y) and (boundary(x) or boundary(y)):
      out.add((ii,xslot,jj,yslot,torus(x)))
 return out
def map_record(H,a,records):
 lookup={}
 for i,p,q,v in records:lookup.setdefault(sig(p,q),[]).append((i,p,q,v))
 result={}
 slot_map={}
 for i,p,q,v in records:
  P=affine(H,a,p);Qp=affine(H,a,q)
  target=sig(P,Qp)
  candidates=lookup.get(target,[])
  assert len(candidates)==1,("target segment ambiguous/missing",i,target,len(candidates))
  j,r,s,w=candidates[0]
  # Determine whether the target record orientation agrees with the affine image.
  same=torus(P)==torus(r) and torus(Qp)==torus(s)
  reverse=torus(P)==torus(s) and torus(Qp)==torus(r)
  assert same or reverse,("endpoint orientation mismatch",i,j)
  result[i]=j
  slot_map[i]=(0,1) if same else (1,0)
 assert len(set(result.values()))==len(records),"affine segment map not bijective"
 return result,slot_map
def main():
 for name,(H,a) in MODELS.items():
  records=make_records(H)
  adj=adjacency(records)
  perm,slots=map_record(H,a,records)
  transformed=set()
  for i,si,j,sj,vertex in adj:
   ti=perm[i];tj=perm[j]
   tsi=slots[i][si];tsj=slots[j][sj]
   P=affine(H,a,tuple(next(p for k,p,q,v in records if k==i) if si==0 else next(q for k,p,q,v in records if k==i)))
   transformed.add((min(ti,tj),tsi if ti<tj else tsj,max(ti,tj),tsj if ti<tj else tsi,torus(P)))
  # Rebuild expected adjacency and compare endpoint class + incidence slots after mapping.
  expected=set()
  for ii,p,q,v in records:
   for jj,r,s,w in records:
    if jj<=ii or primitive(v)!=primitive(w):continue
    for x,xslot in ((p,0),(q,1)):
     for y,yslot in ((r,0),(s,1)):
      if torus(x)==torus(y) and (boundary(x) or boundary(y)):
       expected.add((ii,xslot,jj,yslot,torus(x)))
  # Compare as unordered pair of (record,slot) incidences, which is invariant under edge reorientation.
  canon=lambda data:frozenset((frozenset(((i,si),(j,sj))),vertex) for i,si,j,sj,vertex in data)
  image_data=[]
  for i,si,j,sj,vertex in adj:
   ti,tj=perm[i],perm[j]
   image_data.append((ti,slots[i][si],tj,slots[j][sj],torus(affine(H,a,tuple(next(p if si==0 else q for k,p,q,v in records if k==i))))))
  assert canon(image_data)==canon(expected),(name,"affine adjacency/slot relation not invariant")
  print(f"{name}: {len(records)} pieces; {len(adj)} boundary adjacency incidences; segment permutation bijective; adjacency slots invariant.")
 print("PASS: affine map preserves the enumerated boundary-gluing adjacency relation with endpoint incidence slots.")
 print("Scope: finite segment descriptors and tested boundary candidates only; no maximal-edge or CW-completeness claim.")

if __name__=="__main__":main()
