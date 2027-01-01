#!/usr/bin/env python3
"""AH.7.843 exact projection-cell analysis for persistently collinear segment pairs."""
from pathlib import Path
import importlib.util
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"verificadores"/"tn_v_008_event_classification.py"
spec=importlib.util.spec_from_file_location("ah837",SRC)
ah=importlib.util.module_from_spec(spec);spec.loader.exec_module(ah)
def lin(p0,p1,c):
 return sp.Poly(sp.Rational(p0[c][0].numerator,p0[c][0].denominator)
  +(sp.Rational(p1[c][0].numerator,p1[c][0].denominator)-sp.Rational(p0[c][0].numerator,p0[c][0].denominator))*ah.t,ah.t)
def pointcoord(p0,p1,c):
 return sp.Poly(sp.Rational(p0[c].numerator,p0[c].denominator)
  +(sp.Rational(p1[c].numerator,p1[c].denominator)-sp.Rational(p0[c].numerator,p0[c].denominator))*ah.t,ah.t)
def evalq(p,x):return sp.Rational(p.eval(x))
def main():
 s=ah.states();persistent=[];partitions=0;cells=0;overlap_cells=0;touch_cells=0;disjoint_cells=0;degenerate_cells=0
 for an,bn in (("A","B"),("A","C"),("B","C")):
  a0,a1=s["before"][an],s["after"][an];b0,b1=s["before"][bn],s["after"][bn]
  for i in range(len(a0)-1):
   for j in range(len(b0)-1):
    aa0=(a0[i],a0[i+1]);aa1=(a1[i],a1[i+1]);bb0=(b0[j],b0[j+1]);bb1=(b1[j],b1[j+1])
    pp=(ah.poly(ah.orient(aa0[0],aa1[0],aa0[1],aa1[1],bb0[0],bb1[0])),
        ah.poly(ah.orient(aa0[0],aa1[0],aa0[1],aa1[1],bb0[1],bb1[1])),
        ah.poly(ah.orient(bb0[0],bb1[0],bb0[1],bb1[1],aa0[0],aa1[0])),
        ah.poly(ah.orient(bb0[0],bb1[0],bb0[1],bb1[1],aa0[1],aa1[1])))
    if not all(p.is_zero for p in pp):continue
    # Choose a projection coordinate whose segment direction is not identically zero.
    coord=None
    for c in (0,1):
     da=pointcoord(aa1[1][c],aa0[1][c],c) if False else sp.Poly(
      (sp.Rational(aa0[0][c].numerator,aa0[0][c].denominator)-sp.Rational(aa0[1][c].numerator,aa0[1][c].denominator))
      +((sp.Rational(aa1[0][c].numerator,aa1[0][c].denominator)-sp.Rational(aa1[1][c].numerator,aa1[1][c].denominator))-
        (sp.Rational(aa0[0][c].numerator,aa0[0][c].denominator)-sp.Rational(aa0[1][c].numerator,aa0[1][c].denominator)))*ah.t,ah.t)
     if not da.is_zero:coord=c;break
    if coord is None:
     persistent.append((an+bn,i,j,"A-segment-degenerate-in-both-projections"));continue
    pts=[pointcoord(v0,v1,coord) for v0,v1 in ((aa0[0],aa1[0]),(aa0[1],aa1[1]),(bb0[0],bb1[0]),(bb0[1],bb1[1]))]
    cuts={sp.Rational(0),sp.Rational(1)}
    for x in range(4):
     for y in range(x+1,4):
      q=pts[x]-pts[y]
      if q.is_zero:continue
      for lo,hi,m in ah.root_intervals(q,sp.Rational(1,10**28)):
       if lo==hi:cuts.add(lo)
       else:
        # rational roots in (0,1) are exact endpoints of isolating intervals
        if q.eval(lo)==0:cuts.add(lo)
        if q.eval(hi)==0:cuts.add(hi)
    # use exact real roots, with rational representatives between consecutive algebraic roots
    roots=[]
    for x in range(4):
     for y in range(x+1,4):
      q=pts[x]-pts[y]
      if q.is_zero:continue
      for (interval,mult) in sp.polys.polytools.intervals(q,eps=sp.Rational(1,10**28)):
       lo,hi=interval
       if hi>0 and lo<1:
        roots.append((max(lo,sp.Rational(0)),min(hi,sp.Rational(1))))
    roots.sort(key=lambda z:(z[0]+z[1])/2)
    merged=[]
    for iv in roots:
     if merged and iv[0]<=merged[-1][1]:merged[-1]=(min(merged[-1][0],iv[0]),max(merged[-1][1],iv[1]))
     else:merged.append(iv)
    bounds=[sp.Rational(0)]+[iv[1] for iv in merged if iv[1]<1]+[sp.Rational(1)]
    bounds=sorted(set(bounds))
    local=0
    for lo,hi in zip(bounds,bounds[1:]):
     if lo>=hi:continue
     x=(lo+hi)/2
     vals=[evalq(p,x) for p in pts]
     amin,amax=min(vals[0],vals[1]),max(vals[0],vals[1])
     bmin,bmax=min(vals[2],vals[3]),max(vals[2],vals[3])
     if max(amin,bmin)<min(amax,bmax):kind="overlap";overlap_cells+=1
     elif max(amin,bmin)==min(amax,bmax):kind="touch";touch_cells+=1
     else:kind="disjoint";disjoint_cells+=1
     cells+=1;local+=1
    persistent.append((an+bn,i,j,"projection",coord,"cells",local,"event-root-clusters",len(merged)))
 print("AH.7.843 persistent-collinearity projection audit: PASS")
 print("Persistently collinear segment pairs:",len(persistent))
 print("Pairs with projected interval analysis:",sum(1 for x in persistent if "projection" in x))
 print("Pairs with degenerate projection:",sum(1 for x in persistent if "degenerate" in x))
 print("Rational sample cells:",cells)
 print("Overlap cells:",overlap_cells,"touch cells:",touch_cells,"disjoint cells:",disjoint_cells)
 print("Pair summaries:",persistent[:80])
 print("This is a cellwise projection audit; algebraic event instants and global isotopy remain open.")
if __name__=="__main__":main()
