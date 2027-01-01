#!/usr/bin/env python3
"""AH.7.880: endpoint-fixed graph isomorphism, with degree-2 subdivisions suppressed."""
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
    if 0<=t<=1 and 0<=u<=1: return (a[0]+t*r[0],a[1]+t*r[1])
    return None
def parameter(p,a,b):
    d=sub(b,a)
    if d[0]!=0: return Q(p[0]-a[0],d[0])
    if d[1]!=0: return Q(p[1]-a[1],d[1])
    raise AssertionError("zero-length segment")
def edge(a,b): return tuple(sorted((a,b)))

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
                assert p!=q;edges.add(edge(p,q))
    vertices=set(p for path in paths.values() for p in path)|set(crossings.values())
    adj={v:set() for v in vertices}
    for a,b in edges: adj[a].add(b);adj[b].add(a)
    endpoints={}
    for n,path in paths.items(): endpoints["L_"+n]=path[0];endpoints["R_"+n]=path[-1]
    assert len(set(endpoints.values()))==6
    return vertices,edges,adj,endpoints

def core_graph(adj):
    core={v for v in adj if len(adj[v])!=2}
    visited=set();edges=[]
    for v in sorted(core):
        for first in sorted(adj[v]):
            if edge(v,first) in visited: continue
            prev,cur=v,first
            while cur not in core:
                visited.add(edge(prev,cur))
                nxt=[w for w in adj[cur] if w!=prev]
                assert len(nxt)==1,(cur,nxt)
                prev,cur=cur,nxt[0]
            visited.add(edge(prev,cur))
            edges.append((v,cur,first,prev))
    assert visited=={e for e in (edge(a,b) for a in adj for b in adj[a])}
    rotations={v:[] for v in core}
    for i,(a,b,first_a,last_b) in enumerate(edges):
        rotations[a].append((i,sub(first_a,a)))
        rotations[b].append((i,sub(last_b,b)))
    return core,edges,rotations

def half(v):
    x,y=v
    return 0 if (y>0 or (y==0 and x>=0)) else 1
def angle_cmp(a,b):
    ha,hb=half(a),half(b)
    if ha!=hb: return -1 if ha<hb else 1
    c=cross(a,b)
    if c: return -1 if c>0 else 1
    return 0
def cyclic_equal(a,b):
    if len(a)!=len(b): return False
    if not a: return True
    return any(all(a[i]==b[(i+k)%len(b)] for i in range(len(a))) for k in range(len(a)))
def cyclic_equal_reversed(a,b): return cyclic_equal(a,tuple(reversed(b)))
def ordered_rotation(rot):
    return tuple(i for i,_ in sorted(rot,key=cmp_to_key(lambda x,y:angle_cmp(x[1],y[1]))))

def main():
    root=ET.parse(SVG).getroot()
    vb,eb,ab,lb=make_graph(root,"before")
    va,ea,aa,la=make_graph(root,"after")
    assert len(vb)==len(va)==15 and len(eb)==len(ea)==15
    fixed={lb[k]:la[k] for k in sorted(lb)}
    cb,edges_b,rot_b=core_graph(ab)
    ca,edges_a,rot_a=core_graph(aa)
    assert len(cb)==len(ca)==9
    b4=sorted(v for v in cb if len(ab[v])==4);a4=sorted(v for v in ca if len(aa[v])==4)
    assert len(b4)==len(a4)==3
    assert all(v in fixed for v in fixed)
    edge_pairs_a={}
    for j,(a,b,_,_) in enumerate(edges_a): edge_pairs_a.setdefault(edge(a,b),[]).append(j)
    assert all(len(ids)==1 for ids in edge_pairs_a.values()),edge_pairs_a
    core_iso=0;rot_pos=0;rot_neg=0
    for perm in permutations(a4):
        mapping=dict(fixed);mapping.update(zip(b4,perm))
        mapped_pairs=[edge(mapping[a],mapping[b]) for a,b,_,_ in edges_b]
        if sorted(mapped_pairs)!=sorted(edge(a,b) for a,b,_,_ in edges_a): continue
        core_iso+=1
        edge_map={}
        for i,(a,b,_,_) in enumerate(edges_b):
            ids=edge_pairs_a[edge(mapping[a],mapping[b])]
            assert len(ids)==1
            edge_map[i]=ids[0]
        pos=True;neg=True
        for v in cb:
            src=tuple(edge_map[i] for i in ordered_rotation(rot_b[v]))
            tgt=ordered_rotation(rot_a[mapping[v]])
            if not cyclic_equal(src,tgt): pos=False
            if not cyclic_equal_reversed(src,tgt): neg=False
        if pos: rot_pos+=1
        if neg: rot_neg+=1
    print("RAW_GRAPH_VERTICES_EDGES",len(vb),len(eb),len(va),len(ea))
    print("TOPOLOGICAL_CORE_VERTICES_EDGES",len(cb),len(edges_b),len(ca),len(edges_a))
    print("CORE_DEGREES_BEFORE",sorted(len(ab[v]) for v in cb))
    print("CORE_DEGREES_AFTER",sorted(len(aa[v]) for v in ca))
    print("FIXED_ENDPOINTS",sorted(lb))
    print("ENDPOINT_FIXED_CORE_GRAPH_ISOMORPHISMS",core_iso)
    print("ROTATION_SYSTEM_ISOMORPHISMS_PRESERVING",rot_pos)
    print("ROTATION_SYSTEM_ISOMORPHISMS_REVERSING",rot_neg)
    print("DEGREE_2_BENDS_SUPPRESSED",True)
    print("STRAND_AND_CROSSING_PAIR_LABELS_IGNORED",True)
    if core_iso==0:
        print("TOPOLOGICAL_GRAPH_ISOMORPHISM_FIXING_ENDPOINTS: NONE")
    else:
        print("TOPOLOGICAL_GRAPH_ISOMORPHISM_FIXING_ENDPOINTS: EXISTS")
    print("No conclusion about 3D ambient isotopy; projected diagrams may change")
    print("through Reidemeister events. No global PL disk map is constructed.")

if __name__=="__main__": main()
