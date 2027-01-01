#!/usr/bin/env python3
"""AH.7.878: exact planar embedded graph extracted from complete three-strand PL traces."""
from pathlib import Path
from fractions import Fraction as Q
import re, xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
SVG=ROOT/"diagramas"/"reidemeister-III.svg"
NAMES=("A","B","C")
PAIRS=(("A","B"),("A","C"),("B","C"))

def parse(root,panel,name):
    node=root.find(f".//*[@id='riii-{panel}-{name}']")
    assert node is not None
    tok=re.findall(r"[ML]|-?\d+(?:\.\d+)?",node.attrib["d"])
    pts=[];i=0
    while i<len(tok):
        assert tok[i] in ("M","L")
        x,y=Q(tok[i+1]),Q(tok[i+2])
        if panel=="after": x-=800
        pts.append((x,y));i+=3
    return tuple(pts)

def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def on_segment(p,a,b):
    return cross(sub(b,a),sub(p,a))==0 and min(a[0],b[0])<=p[0]<=max(a[0],b[0]) and min(a[1],b[1])<=p[1]<=max(a[1],b[1])
def intersection(a,b,c,d):
    r=sub(b,a);s=sub(d,c);den=cross(r,s)
    if den==0: return None
    z=sub(c,a);t=Q(cross(z,s),den);u=Q(cross(z,r),den)
    if 0<=t<=1 and 0<=u<=1:
        return (a[0]+t*r[0],a[1]+t*r[1])
    return None
def parameter(p,a,b):
    d=sub(b,a)
    if d[0]!=0: return Q(p[0]-a[0],d[0])
    if d[1]!=0: return Q(p[1]-a[1],d[1])
    raise AssertionError("zero-length segment")

def main():
    root=ET.parse(SVG).getroot()
    for panel in ("before","after"):
        paths={n:parse(root,panel,n) for n in NAMES}
        marks={n:set(path) for n,path in paths.items()}
        crossings={}
        for a,b in PAIRS:
            hits=set()
            for p,q in zip(paths[a],paths[a][1:]):
                for r,s in zip(paths[b],paths[b][1:]):
                    h=intersection(p,q,r,s)
                    if h is not None: hits.add(h)
            assert len(hits)==1,(panel,a+b,hits)
            point=next(iter(hits));crossings[a+b]=point
            marks[a].add(point);marks[b].add(point)
        # Split every original PL edge at all marked vertices lying on it.
        edges=set()
        for name,path in paths.items():
            for a,b in zip(path,path[1:]):
                pts=sorted((p for p in marks[name] if on_segment(p,a,b)),key=lambda p:parameter(p,a,b))
                assert pts[0]==a and pts[-1]==b,(panel,name,a,b,pts)
                for p,q in zip(pts,pts[1:]):
                    assert p!=q
                    edges.add(tuple(sorted((p,q))))
        vertices=set(p for path in paths.values() for p in path)
        vertices.update(crossings.values())
        # Connectedness via graph traversal.
        adj={v:set() for v in vertices}
        for a,b in edges: adj[a].add(b);adj[b].add(a)
        seen=set();stack=[next(iter(vertices))]
        while stack:
            v=stack.pop()
            if v in seen: continue
            seen.add(v);stack.extend(adj[v]-seen)
        assert seen==vertices,(panel,"graph disconnected",len(seen),len(vertices))
        # For a connected planar graph embedded in the plane, Euler gives F=2-V+E.
        faces=2-len(vertices)+len(edges)
        assert faces>=1
        degrees=sorted(len(adj[v]) for v in vertices)
        print("PANEL",panel)
        print("STRAND_VERTICES",sum(len(p) for p in paths.values()))
        print("DISTINCT_GRAPH_VERTICES",len(vertices))
        print("EDGES_AFTER_CROSSING_SUBDIVISION",len(edges))
        print("EULER_FACES",faces)
        print("DEGREE_SEQUENCE",degrees)
        print("CROSSINGS",crossings)
        print("CONNECTED_GRAPH: PASS")
        print("EULER_IDENTITY",len(vertices),"-",len(edges),"+",faces,"= 2")
    print("AH.7.878 exact planar PL graph extraction: PASS")
    print("The complete strand traces are encoded as finite planar graphs")
    print("with exact crossing vertices and subdivided edges.")
    print("This is combinatorial/planar data, not a disk homeomorphism")
    print("between panels or a three-dimensional ambient isotopy.")

if __name__=="__main__": main()
