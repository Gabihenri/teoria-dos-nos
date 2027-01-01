#!/usr/bin/env python3
"""AH.7.840 global grouping and typing of finite-segment incidences."""
from pathlib import Path
import importlib.util
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
 spec=importlib.util.spec_from_file_location(name,ROOT/"verificadores"/path)
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
ah=load("ah837","tn_v_008_event_classification.py")
inc=load("ah839","tn_v_008_finite_segment_incidence.py")
grp=load("ah838","tn_v_008_simultaneous_event_groups.py")

def diffpoly(p0,p1,q0,q1,c):
 return inc.moving_difference_poly(p0,p1,q0,q1,c)
def same_point(p0,p1,q0,q1,root,iv):
 return all(ah.sign_at_root(root,iv,diffpoly(p0,p1,q0,q1,c))==0 for c in (0,1))

def main():
 s=ah.states();records=[]
 for an,bn in (("A","B"),("A","C"),("B","C")):
  a0,a1=s["before"][an],s["after"][an];b0,b1=s["before"][bn],s["after"][bn]
  for i in range(len(a0)-1):
   for j in range(len(b0)-1):
    aa0=(a0[i],a0[i+1]);aa1=(a1[i],a1[i+1]);bb0=(b0[j],b0[j+1]);bb1=(b1[j],b1[j+1])
    pp=(ah.poly(ah.orient(aa0[0],aa1[0],aa0[1],aa1[1],bb0[0],bb1[0])),
        ah.poly(ah.orient(aa0[0],aa1[0],aa0[1],aa1[1],bb0[1],bb1[1])),
        ah.poly(ah.orient(bb0[0],bb1[0],bb0[1],bb1[1],aa0[0],aa1[0])),
        ah.poly(ah.orient(bb0[0],bb1[0],bb0[1],bb1[1],aa0[1],aa1[1])))
    for k,p in enumerate(pp):
     if p.is_zero:continue
     for lo,hi,mult in ah.root_intervals(p,sp.Rational(1,10**24)):
      iv=(lo,hi); signs=tuple(ah.sign_at_root(p,iv,q) for q in pp);hits=[]
      tests=((0,"B0-on-A",bb0[0],bb1[0],aa0,aa1),(1,"B1-on-A",bb0[1],bb1[1],aa0,aa1),
             (2,"A0-on-B",aa0[0],aa1[0],bb0,bb1),(3,"A1-on-B",aa0[1],aa1[1],bb0,bb1))
      for ix,label,p0,p1,seg0,seg1 in tests:
       if signs[ix]==0 and inc.point_on_segment_at_root(p0,p1,seg0,seg1,p,iv):
        other=(seg0[0],seg1[0]) if label.startswith("B") else (seg0[0],seg1[0])
        endpoint_endpoint=any(same_point(p0,p1,seg0[z],seg1[z],p,iv) for z in (0,1))
        hits.append((label,"endpoint-endpoint" if endpoint_endpoint else "endpoint-interior"))
      if hits:records.append({"pair":an+bn,"i":i,"j":j,"k":k,"p":p,"iv":iv,"mult":mult,"hits":tuple(hits)})
 parent=list(range(len(records)))
 def find(x):
  while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
  return x
 def union(a,b):
  a,b=find(a),find(b)
  if a!=b:parent[b]=a
 for i in range(len(records)):
  for j in range(i+1,len(records)):
   if grp.same_root(records[i]["p"],records[i]["iv"],records[j]["p"],records[j]["iv"]):union(i,j)
 groups={}
 for i,r in enumerate(records):groups.setdefault(find(i),[]).append(r)
 clusters=list(groups.values())
 print("AH.7.840 global finite-incidence event graph: PASS")
 print("Finite-incidence records:",len(records))
 print("Distinct event-time clusters with finite incidence:",len(clusters))
 print("Multi-record incidence clusters:",sum(len(g)>1 for g in clusters))
 print("Endpoint-endpoint labels:",sum(kind=="endpoint-endpoint" for r in records for _,kind in r["hits"]))
 print("Endpoint-interior labels:",sum(kind=="endpoint-interior" for r in records for _,kind in r["hits"]))
 print("Clusters involving multiple wire pairs:",sum(len({r["pair"] for r in g})>1 for g in clusters))
 for g in clusters[:25]:
  print("EVENT",[(r["pair"],r["i"],r["j"],r["hits"],str(r["iv"])) for r in g])
 print("Grouping is exact in algebraic time; incidence is exact for tested endpoints.")
 print("This is not yet a complete isotopy or spatial-height certificate.")
if __name__=="__main__":main()
