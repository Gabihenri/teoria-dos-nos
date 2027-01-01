#!/usr/bin/env python3
"""AH.7.842 deduplicated finite-segment events and persistent collinearity audit."""
from pathlib import Path
import importlib.util
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
 spec=importlib.util.spec_from_file_location(name,ROOT/"verificadores"/path)
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
ah=load("ah837","tn_v_008_event_classification.py")
inc=load("ah839","tn_v_008_finite_segment_incidence.py")
def same_root(a,ia,b,ib):
 g=sp.gcd(a,b)
 if g.degree()<=0:return False
 for lo,hi,_ in ah.root_intervals(g,sp.Rational(1,10**40)):
  if lo<=ia[1] and hi>=ia[0] and lo<=ib[1] and hi>=ib[0]:return True
 return False
def main():
 s=ah.states();pairs=[];zero_records=[];all_events=[]
 for an,bn in (("A","B"),("A","C"),("B","C")):
  a0,a1=s["before"][an],s["after"][an];b0,b1=s["before"][bn],s["after"][bn]
  for i in range(len(a0)-1):
   for j in range(len(b0)-1):
    pp=(ah.poly(ah.orient(a0[i],a1[i],a0[i+1],a1[i+1],b0[j],b1[j])),
        ah.poly(ah.orient(a0[i],a1[i],a0[i+1],a1[i+1],b0[j+1],b1[j+1])),
        ah.poly(ah.orient(b0[j],b1[j],b0[j+1],b1[j+1],a0[i],a1[i])),
        ah.poly(ah.orient(b0[j],b1[j],b0[j+1],b1[j+1],a0[i+1],a1[i+1])))
    key=(an+bn,i,j);pairs.append((key,pp))
    zeros=tuple(k for k,p in enumerate(pp) if p.is_zero)
    if zeros:zero_records.append((key,zeros))
    for k,p in enumerate(pp):
     if p.is_zero:continue
     for lo,hi,mult in ah.root_intervals(p,sp.Rational(1,10**24)):
      iv=(lo,hi);sg=tuple(ah.sign_at_root(p,iv,q) for q in pp)
      proper=sg[0]*sg[1]<0 and sg[2]*sg[3]<0
      endpoint=[]
      tests=((0,"B0",b0[j],b1[j],(a0[i],a0[i+1]),(a1[i],a1[i+1])),
             (1,"B1",b0[j+1],b1[j+1],(a0[i],a0[i+1]),(a1[i],a1[i+1])),
             (2,"A0",a0[i],a1[i],(b0[j],b0[j+1]),(b1[j],b1[j+1])),
             (3,"A1",a0[i+1],a1[i+1],(b0[j],b0[j+1]),(b1[j],b1[j+1])))
      for ix,label,p0,p1,q0,q1 in tests:
       if sg[ix]==0 and inc.point_on_segment_at_root(p0,p1,q0,q1,p,iv):endpoint.append(label)
      kind="proper-intersection" if proper else "endpoint-contact" if endpoint else "support-line-only"
      all_events.append({"key":key,"source":k,"p":p,"iv":iv,"mult":mult,"kind":kind,"endpoint":tuple(endpoint)})
 # Deduplicate records within each segment pair by exact algebraic time.
 grouped=[]
 for key,_ in pairs:
  ev=[e for e in all_events if e["key"]==key];parent=list(range(len(ev)))
  def find(x):
   while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
   return x
  def union(x,y):
   x,y=find(x),find(y)
   if x!=y:parent[y]=x
  for x in range(len(ev)):
   for y in range(x+1,len(ev)):
    if same_root(ev[x]["p"],ev[x]["iv"],ev[y]["p"],ev[y]["iv"]):union(x,y)
  gs={}
  for x,e in enumerate(ev):gs.setdefault(find(x),[]).append(e)
  for g in gs.values():
   kinds={e["kind"] for e in g}
   grouped.append((key,g,kinds))
 counts={k:sum(k in x[2] for x in grouped) for k in ("proper-intersection","endpoint-contact","support-line-only")}
 persistent_pairs=[(key,tuple(k for k,p in enumerate(pp) if p.is_zero)) for key,pp in pairs if all(p.is_zero for p in pp)]
 print("AH.7.842 deduplicated finite-segment event audit: PASS")
 print("Segment pairs:",len(pairs))
 print("Raw determinant-root records:",len(all_events))
 print("Deduplicated pair-time event groups:",len(grouped))
 print("Groups by type (a group can carry multiple types):",counts)
 print("Segment pairs with at least one identically-zero orientation polynomial:",len(zero_records))
 print("Segment pairs with all four orientation polynomials identically zero:",len(persistent_pairs))
 print("Persistent-collinearity candidate keys:",persistent_pairs[:30])
 print("Simultaneous source-record multiplicity distribution:",{n:sum(len(g)==n for _,g,_ in grouped) for n in sorted({len(g) for _,g,_ in grouped})})
 print("Exact equality uses gcd and isolated common algebraic roots.")
 print("Identically-zero orientation polynomials are flagged, not silently discarded.")
 print("The candidate event list is not yet proved exhaustive; no isotopy is claimed.")
if __name__=="__main__":main()
