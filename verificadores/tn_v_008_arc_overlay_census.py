#!/usr/bin/env python3
"""AH.7.885: exact overlay census for SVG and normal-form PL arcs."""
from pathlib import Path
import importlib.util
import runpy
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
BRIDGE=ROOT/"verificadores"/"tn_v_008_normal_form_endpoint_bridge.py"
spec=importlib.util.spec_from_file_location("bridge",BRIDGE)
bridge=importlib.util.module_from_spec(spec);spec.loader.exec_module(bridge)
comb=bridge.comb

def sub(a,b): return (sp.simplify(a[0]-b[0]),sp.simplify(a[1]-b[1]))
def add(a,b): return (sp.simplify(a[0]+b[0]),sp.simplify(a[1]+b[1]))
def mul(t,a): return (sp.simplify(t*a[0]),sp.simplify(t*a[1]))
def det(a,b): return sp.simplify(a[0]*b[1]-a[1]*b[0])

def seg_hit(p,q,r,s):
    u=sub(q,p);v=sub(s,r);den=det(u,v);w=sub(r,p)
    if den==0:
        if det(w,u)!=0:return ("disjoint-collinear",None)
        return ("collinear",None)
    a=sp.simplify(det(w,v)/den);b=sp.simplify(det(w,u)/den)
    if 0<=a<=1 and 0<=b<=1:
        return ("point",add(p,mul(a,u)))
    return ("none",None)

def clean(path):
    out=[]
    for p in path:
        p=tuple(map(sp.simplify,p))
        if not out or p!=out[-1]:out.append(p)
    return tuple(out)

def main():
    print("PREREQUISITE AH.882 — exact common-disk transport")
    runpy.run_path(str(BRIDGE),run_name="__main__")
    states=comb.inv.states_on_common_disk()
    src=tuple((sp.Rational(p[0].numerator,p[0].denominator),sp.Rational(p[1].numerator,p[1].denominator)) for p in bridge.transport.MODEL)
    tgt=bridge.target_boundary(src)
    total=0
    for panel in ("before","after"):
        targets=bridge.target_paths(panel)
        source_paths={k:clean(v) for k,v in states[panel].items()}
        target_paths={k:clean(bridge.split_map_path(v,src,tgt)) for k,v in targets.items()}
        for name in ("A","B","C"):
            S=source_paths[name];T=target_paths[name]
            assert S[0]==T[0] and S[-1]==T[-1],(panel,name,"endpoint mismatch")
            assert len(S)>=2 and len(T)>=2
            hits=set();collinear=[]
            for i,(p,q) in enumerate(zip(S,S[1:])):
                for j,(r,s) in enumerate(zip(T,T[1:])):
                    typ,h=seg_hit(p,q,r,s)
                    if typ=="point":hits.add(tuple(map(sp.simplify,h)))
                    elif typ=="collinear":collinear.append((i,j))
            endpoints={S[0],S[-1]}
            interior=hits-endpoints
            assert not collinear,(panel,name,"overlapping source/target segments",collinear)
            assert S[0] in hits and S[-1] in hits,(panel,name,"common endpoints missing",hits)
            assert len(hits)==len(interior)+2
            total+=len(interior)
            print(panel,name,"source vertices",len(S),"target vertices",len(T),
                  "overlay intersections",len(hits),"interior intersections",len(interior))
            print(panel,name,"interior overlay points",tuple(sorted(interior,key=lambda p:(sp.default_sort_key(p[0]),sp.default_sort_key(p[1])))))
    print("AH.7.885 overlay census: PASS")
    print("All six source/target arc pairs share exactly their marked endpoints and have no collinear overlap.")
    print("The exact finite overlay is now available for a subsequent bigon/triangulation isotopy construction.")
    print("This census alone is not an isotopy certificate and does not claim a PL ambient isotopy.")
if __name__=="__main__":main()
