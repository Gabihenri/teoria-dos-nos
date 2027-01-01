#!/usr/bin/env python3
"""AH.7.880: endpoint-fixed unmarked planar graph isomorphism audit for TN-V-008."""
from pathlib import Path
from fractions import Fraction as Q
from functools import cmp_to_key
from itertools import permutations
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
    assert len(pts)>=2 and len(set(pts))>=2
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

def make_graph(root,panel):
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
    edges=set()
    for name,path in paths.items():
        for a,b in zip(path,path[1:]):
            pts=sorted((p for p in marks[name] if on_segment(p,a,b)),key=lambda p:parameter(p,a,b))
            assert pts[0]==a and pts[-1]==b
            for p,q in zip(pts,pts[1:]):
                assert p!=q
                edges.add(tuple(sorted((p,q))))
    vertices=set(p for path in paths.values() for p in path)|set(crossings.values())
    adj={v:set() for v in vertices}
    for a,b in edges: adj[a].add(b);adj[b].add(a)
    endpoints={}
    for n,path in paths.items():
        endpoints["L_"+n]=path[0]
        endpoints["R_"+n]=path[-1]
    assert len(set(endpoints.values()))==6
    return vertices,edges,adj,endpoints,crossings

def half(v):
    x,y=v
    return 0 if (y>0 or (y==0 and x>=0)) else 1

def angle_cmp(a,b):
    ha,hb=half(a),half(b)
    if ha!=hb: return -1 if ha<hb else 1
    c=cross(a,b)
    if c: return -1 if c>0 else 1
    return 0

def rotation(adj,v):
    return tuple(sorted(adj[v],key=cmp_to_key(lambda p,q:angle_cmp(sub(p,v),sub(q,v)))))

def cyclic_equal(a,b):
    if len(a)!=len(b): return False
    if not a: return True
    return any(all(a[i]==b[(i+k)%len(b)] for i in range(len(a))) for k in range(len(b)))

def cyclic_equal_reversed(a,b):
    return cyclic_equal(a,tuple(reversed(b)))

def main():
    root=ET.parse(SVG).getroot()
    vb,eb,ab,lb,cb=make_graph(root,"before")
    va,ea,aa,la,ca=make_graph(root,"after")
    assert len(vb)==len(va)==15 and len(eb)==len(ea)==15
    assert sorted(map(len,ab.values()))==sorted(map(len,aa.values()))
    fixed={lb[k]:la[k] for k in sorted(lb)}
    assert len(set(fixed.values()))==6
    b4=sorted(v for v in vb if len(ab[v])==4)
    a4=sorted(v for v in va if len(aa[v])==4)
    b2=sorted(v for v in vb if len(ab[v])==2)
    a2=sorted(v for v in va if len(aa[v])==2)
    assert len(b4)==len(a4)==3 and len(b2)==len(a2)==6
    iso_count=0; orient_pos=0; orient_neg=0
    sample=None; sample_pos=None; sample_neg=None
    for p4 in permutations(a4):
        for p2 in permutations(a2):
            mapping=dict(fixed);mapping.update(zip(b4,p4));mapping.update(zip(b2,p2))
            mapped_edges={tuple(sorted((mapping[x],mapping[y]))) for x,y in eb}
            if mapped_edges!=ea: continue
            iso_count+=1
            if sample is None: sample=mapping
            pos=True;neg=True
            for v in vb:
                source_order=rotation(ab,v)
                target_order=rotation(aa,mapping[v])
                transported=tuple(mapping[w] for w in source_order)
                if not cyclic_equal(transported,target_order): pos=False
                if not cyclic_equal_reversed(transported,target_order): neg=False
            if pos:
                orient_pos+=1
                if sample_pos is None: sample_pos=mapping
            if neg:
                orient_neg+=1
                if sample_neg is None: sample_neg=mapping
    print("VERTICES_EDGES",len(vb),len(eb),len(va),len(ea))
    print("FIXED_ENDPOINTS",sorted(lb))
    print("DEGREE_CLASSES_BEFORE",sorted(len(ab[v]) for v in vb))
    print("DEGREE_CLASSES_AFTER",sorted(len(aa[v]) for v in va))
    print("ENDPOINT_FIXED_ABSTRACT_GRAPH_ISOMORPHISMS",iso_count)
    print("ORIENTATION_PRESERVING_ROTATION_SYSTEM_ISOMORPHISMS",orient_pos)
    print("ORIENTATION_REVERSING_ROTATION_SYSTEM_ISOMORPHISMS",orient_neg)
    print("CROSSING_PAIR_LABELS_IGNORED",True)
    print("STRAND_LABELS_AND_STRAND_PATHS_IGNORED",True)
    if iso_count:
        print("ABSTRACT_ENDPOINT_FIXED_GRAPH_ISOMORPHISM: EXISTS")
    else:
        print("ABSTRACT_ENDPOINT_FIXED_GRAPH_ISOMORPHISM: NONE")
    if orient_pos:
        print("ORIENTED_PLANAR_MAP_COMBINATORICS: EXISTS")
    elif orient_neg:
        print("ORIENTED_PLANAR_MAP_COMBINATORICS: ONLY_ORIENTATION_REVERSING")
    else:
        print("ORIENTED_PLANAR_MAP_COMBINATORICS: NONE")
    print("This forgets strand and crossing-pair labels; it is not a map")
    print("of the tangle traces and does not prove PL equivalence,")
    print("boundary-relative isotopy, or 3D ambient isotopy.")

if __name__=="__main__": main()
