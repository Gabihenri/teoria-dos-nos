#!/usr/bin/env python3
"""AH.7.877: exact convex enclosure of all three complete SVG strand traces."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from fractions import Fraction as Q

ROOT=Path(__file__).resolve().parents[1]
SVG=ROOT/"diagramas"/"reidemeister-III.svg"
NAMES=("A","B","C")
LABELS=("R_B","R_A","R_C","L_B","L_A","L_C")

def parse(root,panel,name):
    node=root.find(f".//*[@id='riii-{panel}-{name}']")
    assert node is not None
    tokens=re.findall(r"[ML]|-?\d+(?:\.\d+)?",node.attrib["d"])
    out=[];i=0
    while i<len(tokens):
        assert tokens[i] in ("M","L")
        x,y=Q(tokens[i+1]),Q(tokens[i+2])
        if panel=="after": x-=800
        out.append((x,y));i+=3
    return tuple(out)

def cross(o,a,b):
    return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])

def hull(points):
    pts=sorted(set(points))
    assert len(pts)>=3
    lo=[]
    for p in pts:
        while len(lo)>=2 and cross(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    hi=[]
    for p in reversed(pts):
        while len(hi)>=2 and cross(hi[-2],hi[-1],p)<=0: hi.pop()
        hi.append(p)
    return tuple(lo[:-1]+hi[:-1])

def on_segment(p,a,b):
    return cross(a,b,p)==0 and min(a[0],b[0])<=p[0]<=max(a[0],b[0]) and min(a[1],b[1])<=p[1]<=max(a[1],b[1])

def on_boundary(p,poly):
    return any(on_segment(p,a,b) for a,b in zip(poly,poly[1:]+poly[:1]))

def inside_or_boundary(p,poly):
    signs=[cross(a,b,p) for a,b in zip(poly,poly[1:]+poly[:1])]
    return all(v>=0 for v in signs)

def main():
    root=ET.parse(SVG).getroot()
    for panel in ("before","after"):
        paths={n:parse(root,panel,n) for n in NAMES}
        points=[p for path in paths.values() for p in path]
        boundary=hull(points)
        assert len(boundary)>=3
        assert all(inside_or_boundary(p,boundary) for p in points)
        marks={
          "L_A":paths["A"][0],"L_B":paths["B"][0],"L_C":paths["C"][0],
          "R_A":paths["A"][-1],"R_B":paths["B"][-1],"R_C":paths["C"][-1],
        }
        for label,p in marks.items():
            assert on_boundary(p,boundary),(panel,label,p,"not on hull boundary")
        # Every strand segment is contained in the convex hull because
        # its endpoints are in the hull and the hull is convex.
        print("PANEL",panel,"strand vertices",sum(map(len,paths.values())),
              "convex hull vertices",len(boundary))
        print("HULL",panel,boundary)
        print("ALL SIX MARKED ENDPOINTS ON HULL BOUNDARY")
        print("ALL COMPLETE STRAND SEGMENTS IN CLOSED CONVEX HULL")
    print("AH.7.877 exact convex enclosure: PASS")
    print("The full three-strand diagrams, not just their endpoints,")
    print("admit a common-disk enclosure by convex polygons.")
    print("This is a domain construction only; it does not yet give a")
    print("boundary-mark-preserving PL homeomorphism or an isotopy.")

if __name__=="__main__": main()
