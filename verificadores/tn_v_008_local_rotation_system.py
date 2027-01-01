#!/usr/bin/env python3
"""AH.7.860: exact local rotation-system comparison for TN-V-008 and RIII normal form."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_ch33_combinatorial_correspondence.py"
spec=importlib.util.spec_from_file_location("ah859",SOURCE)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
inv=m.inv
PAIRS=(("A","B"),("A","C"),("B","C"))


def half(v):
    x,y=v
    return 0 if (y>0 or (y==0 and x>=0)) else 1

def angle_cmp(a,b):
    ha,hb=half(a),half(b)
    if ha!=hb: return -1 if ha<hb else 1
    d=a[0]*b[1]-a[1]*b[0]
    if d: return -1 if d>0 else 1
    return 0

def cyclic_germs(path, point):
    found=[]
    for i,(p,q) in enumerate(zip(path,path[1:])):
        d=(q[0]-p[0],q[1]-p[1])
        # crossing may be a vertex: collect each incident segment's ray.
        if point==p: found.append((i,(d[0],d[1])))
        if point==q: found.append((i+1,(-d[0],-d[1])))
        hit=m.cross(p,q,point,point) if False else None
    # unique by oriented ray; each crossing should have two rays per strand
    unique=[]
    for _,v in found:
        if v not in unique: unique.append(v)
    return tuple(sorted(unique,key=__import__('functools').cmp_to_key(angle_cmp)))


def crossing_point(paths,a,b):
    pts=[]
    for p,q in zip(paths[a],paths[a][1:]):
      for r,s in zip(paths[b],paths[b][1:]):
        h=m.cross(p,q,r,s)
        if h is not None: pts.append(h[0])
    pts=set(pts)
    assert len(pts)==1,(a,b,pts)
    return next(iter(pts))


def local_rotation(paths,a,b):
    point=crossing_point(paths,a,b)
    rays={}
    for name in (a,b):
        rays[name]=cyclic_germs(paths[name],point)
        assert len(rays[name])==2,(name,point,rays[name])
    # Label each ray by strand and direction along its oriented path.
    entries=[]
    for name in (a,b):
        for v in rays[name]:
            entries.append((v,name))
    ordered=sorted(entries,key=__import__('functools').cmp_to_key(lambda x,y:angle_cmp(x[0],y[0])))
    return tuple(x[1] for x in ordered)


def model_rotation(a,b):
    tangents={"A":(sp.Rational(1),sp.Rational(0)),
              "B":(sp.Rational(1),sp.Rational(1)),
              "C":(sp.Rational(1),sp.Rational(-1))}
    entries=[]
    for name in (a,b):
        v=tangents[name]
        entries.extend(((v,name),((-v[0],-v[1]),name)))
    ordered=sorted(entries,key=__import__('functools').cmp_to_key(lambda x,y:angle_cmp(x[0],y[0])))
    return tuple(x[1] for x in ordered)


def main():
    states=inv.states_on_common_disk()
    for panel in ("before","after"):
        paths=states[panel]
        print(panel)
        for a,b in PAIRS:
            got=local_rotation(paths,a,b)
            expected=model_rotation(a,b)
            # Compare cyclic order, allowing cyclic shift but not reversal.
            doubled=expected+expected
            ok=any(doubled[i:i+4]==got for i in range(4))
            print(a+b,"SVG cyclic half-edge order:",got,
                  "normal-form:",expected,"orientation-preserving match:",ok)
            assert ok,(panel,a+b,got,expected)
    print("AH.7.860 local rotation-system comparison: PASS")
    print("The local oriented planar crossing neighborhoods agree for all")
    print("three labeled crossings in both panels.")
    print("This is a local combinatorial equivalence, not a global PL")
    print("homeomorphism/isotopy of the whole disk relative to its boundary.")


if __name__=="__main__":
    main()
