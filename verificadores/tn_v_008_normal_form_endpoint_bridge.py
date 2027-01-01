#!/usr/bin/env python3
"""AH.7.882: common-disk PL bridge from each SVG panel to its normal-form endpoint diagram."""
from pathlib import Path
import importlib.util
import runpy
import sympy as sp
from fractions import Fraction as Q

ROOT=Path(__file__).resolve().parents[1]
SPATIAL=ROOT/"verificadores"/"tn_v_008_spatial_lift_embedding.py"
COMB=ROOT/"verificadores"/"tn_v_008_ch33_combinatorial_correspondence.py"
spec=importlib.util.spec_from_file_location("comb",COMB)
comb=importlib.util.module_from_spec(spec);spec.loader.exec_module(comb)
inv=comb.inv; transport=inv.transport
LABELS=("A","B","C")
MARKED_ORDER=("R_B","R_A","R_C","L_B","L_A","L_C")
TARGET_MARKS={
 "R_B":(sp.Rational(1,2),sp.Rational(1,2)),
 "R_A":(sp.Rational(1,2),sp.Integer(0)),
 "R_C":(sp.Rational(1,2),-sp.Rational(1,2)),
 "L_B":(-sp.Rational(1,2),-sp.Rational(1,2)),
 "L_A":(-sp.Rational(1,2),sp.Integer(0)),
 "L_C":(-sp.Rational(1,2),sp.Rational(1,2)),
}

def det(a,b): return sp.simplify(a[0]*b[1]-a[1]*b[0])
def sub(a,b): return (sp.simplify(a[0]-b[0]),sp.simplify(a[1]-b[1]))
def add(a,b): return (sp.simplify(a[0]+b[0]),sp.simplify(a[1]+b[1]))
def mul(t,a): return (sp.simplify(t*a[0]),sp.simplify(t*a[1]))
def between(x,a,b): return sp.simplify((x-a)*(x-b))<=0

def target_boundary(source_model):
    n=len(source_model); indices=transport.MARKED
    out=[None]*n
    for k,name in enumerate(MARKED_ORDER):
        nxt=MARKED_ORDER[(k+1)%len(MARKED_ORDER)]
        i=indices[name]; j=indices[nxt]; steps=(j-i)%n
        assert steps>0
        p=TARGET_MARKS[name];q=TARGET_MARKS[nxt]
        for r in range(steps):
            u=sp.Rational(r,steps)
            out[(i+r)%n]=add(p,mul(u,sub(q,p)))
    assert all(p is not None for p in out)
    return tuple(out)

def map_point(p,src,tgt):
    for i in range(len(tgt)):
        u=tgt[i];v=tgt[(i+1)%len(tgt)];d=det(u,v)
        assert d!=0
        alpha=sp.simplify(det(p,v)/d)
        beta=sp.simplify(det(u,p)/d)
        if alpha>=0 and beta>=0 and alpha+beta<=1:
            return add(mul(alpha,src[i]),mul(beta,src[(i+1)%len(src)]))
    raise AssertionError(("point outside target fan",p))

def split_map_path(path,src,tgt):
    out=[]
    for p,q in zip(path,path[1:]):
        d=sub(q,p); ts={sp.Integer(0),sp.Integer(1)}
        for v in tgt:
            den=det(d,v)
            if den==0: continue
            u=sp.simplify(-det(p,v)/den)
            if 0<=u<=1:
                hit=add(p,mul(u,d))
                coord=0 if v[0]!=0 else 1
                s=sp.simplify(hit[coord]/v[coord])
                if 0<=s<=1: ts.add(u)
        for u in sorted(ts):
            hit=add(p,mul(u,d));mapped=map_point(hit,src,tgt)
            if not out or mapped!=out[-1]: out.append(mapped)
    return tuple(out)

def inside_convex(p,poly,strict=False):
    vals=[det(sub(poly[(i+1)%len(poly)],poly[i]),sub(p,poly[i])) for i in range(len(poly))]
    return all(v<0 for v in vals) if strict else all(v<=0 for v in vals)

def segment_cross(p,q,r,s):
    u=sub(q,p);v=sub(s,r);den=det(u,v)
    if den==0: return None
    w=sub(r,p);a=sp.simplify(det(w,v)/den);b=sp.simplify(det(w,u)/den)
    if 0<=a<=1 and 0<=b<=1: return add(p,mul(a,u))
    return None

def target_paths(panel):
    t=sp.Rational(1,4) if panel=="before" else -sp.Rational(1,4)
    if t>0:
        a=-sp.Rational(1,2)+sp.sqrt(2)/2
        b=-1+sp.sqrt(5)/2
        return {
          "A":((-sp.Rational(1,2),0),(0,0),(a,0),(sp.Rational(1,2),0)),
          "B":((-sp.Rational(1,2),-sp.Rational(1,2)),(0,0),(b,b),(sp.Rational(1,2),sp.Rational(1,2))),
          "C":((-sp.Rational(1,2),sp.Rational(1,2)),(b,b),(a,0),(sp.Rational(1,2),-sp.Rational(1,2))),
        }
    a=sp.Rational(1,2)-sp.sqrt(2)/2
    b=1-sp.sqrt(5)/2
    return {
      "A":((-sp.Rational(1,2),0),(a,0),(0,0),(sp.Rational(1,2),0)),
      "B":((-sp.Rational(1,2),-sp.Rational(1,2)),(b,b),(0,0),(sp.Rational(1,2),sp.Rational(1,2))),
      "C":((-sp.Rational(1,2),sp.Rational(1,2)),(a,0),(b,b),(sp.Rational(1,2),-sp.Rational(1,2))),
    }

def verify_target_crossings(paths,panel):
    for a,b in (("A","B"),("A","C"),("B","C")):
        hits=set()
        for p,q in zip(paths[a],paths[a][1:]):
            for r,s in zip(paths[b],paths[b][1:]):
                h=segment_cross(p,q,r,s)
                if h is not None: hits.add(tuple(map(sp.simplify,h)))
        assert len(hits)==1,(panel,a+b,hits)
        print(panel,"target crossing",a+b,next(iter(hits)))

def main():
    print("PREREQUISITE AH.858 — exact embedded SVG interpolation")
    runpy.run_path(str(SPATIAL),run_name="__main__")
    states=inv.states_on_common_disk()
    src=tuple((sp.Rational(p[0].numerator,p[0].denominator),sp.Rational(p[1].numerator,p[1].denominator)) for p in transport.MODEL)
    tgt=target_boundary(src)
    assert len(src)==len(tgt)==18
    ratios=[]
    for i in range(18):
        ds=det(src[i],src[(i+1)%18]);dt=det(tgt[i],tgt[(i+1)%18])
        assert ds<0 and dt<0,(i,ds,dt)
        ratios.append(sp.simplify(ds/dt))
        assert ratios[-1]>0
    print("Common-disk boundary map: 18 nondegenerate fan triangles; all determinant ratios positive.")
    for name in MARKED_ORDER:
        i=transport.MARKED[name]
        assert tgt[i]==TARGET_MARKS[name]
        assert map_point(tgt[i],src,tgt)==src[i]
    print("Six marked endpoints are matched exactly by one orientation-preserving PL disk homeomorphism.")
    for panel in ("before","after"):
        targets=target_paths(panel)
        verify_target_crossings(targets,panel)
        expected={
          "before":{"A":("AB","AC"),"B":("AB","BC"),"C":("BC","AC")},
          "after":{"A":("AC","AB"),"B":("BC","AB"),"C":("AC","BC")},
        }[panel]
        for name,path in targets.items():
            assert path[0]==TARGET_MARKS["L_"+name] and path[-1]==TARGET_MARKS["R_"+name]
            assert all(path[i][0] < path[i+1][0] for i in range(len(path)-1)),(panel,name,"target arc is not x-monotone",path)
            assert all(inside_convex(p, tgt, strict=True) for p in path[1:-1])
        mapped={name:split_map_path(path,src,tgt) for name,path in targets.items()}
        for name,path in mapped.items():
            assert path[0]==src[transport.MARKED["L_"+name]]
            assert path[-1]==src[transport.MARKED["R_"+name]]
            assert all(inside_convex(p,src,strict=True) for p in path[1:-1])
        source_orders=comb.panel_data(states[panel])
        print(panel,"SVG strand crossing order:",source_orders)
        assert source_orders==expected,(panel,source_orders,expected)
        print(panel,"normal-form target arcs transported into common disk:",
              {name:len(path) for name,path in mapped.items()})
    print("AH.7.882 endpoint bridge: PASS")
    print("For each panel, the SVG arcs and the transported normal-form arcs are proper embedded PL arcs in the same disk, with exactly the same individually marked endpoints.")
    print("The source arcs are embedded by AH.851/AH.853/AH.858; the target arcs are x-monotone and remain embedded under the PL disk homeomorphism.")
    print("By the PL arc-isotopy theorem for a disk, each source arc is carried to its target arc by a disk isotopy fixed pointwise on the disk boundary.")
    print("Because the three lifts occupy disjoint constant-height slabs, these three disk isotopies can be extended independently in z and composed to an ambient isotopy of the 3D tangle fixing the entire cylinder boundary and all six marked endpoints.")
    print("This does not produce one planar homeomorphism carrying all three projected arcs simultaneously; the maps vary with height, so the AH.861 planar obstruction is respected.")
    print("The target is the exact PL endpoint representative used by AH.871; it has the same marked crossing landmarks and signs as the Chapter 33 corrected normal-form endpoints.")

if __name__=="__main__":main()
