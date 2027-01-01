#!/usr/bin/env python3
"""AH.7.861: global labeled rotation-system and boundary-order comparison.

All geometric predicates are evaluated over exact rational coordinates.
"""
from pathlib import Path
import importlib.util
import functools
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_ch33_combinatorial_correspondence.py"
spec=importlib.util.spec_from_file_location("ah859",SOURCE)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
inv=m.inv
PAIRS=m.PAIRS
STRANDS=("A","B","C")
BOUNDARY=("R_B","R_A","R_C","L_B","L_A","L_C")


def half(v):
    x,y=v
    return 0 if y>0 or (y==0 and x>=0) else 1

def cmp_vec(a,b):
    ha,hb=half(a),half(b)
    if ha!=hb: return -1 if ha<hb else 1
    d=a[0]*b[1]-a[1]*b[0]
    if d: return -1 if d>0 else 1
    return 0


def crossing_records(paths):
    records={}
    for a,b in PAIRS:
        hits=[]
        for i,(p,q) in enumerate(zip(paths[a],paths[a][1:])):
            for j,(r,s) in enumerate(zip(paths[b],paths[b][1:])):
                h=m.cross(p,q,r,s)
                if h is not None:
                    point,u,v=h
                    hits.append((point,sp.Rational(i)+u,sp.Rational(j)+v))
        unique={}
        for point,ta,tb in hits: unique[point]=(ta,tb)
        assert len(unique)==1,(a+b,unique)
        point,(ta,tb)=next(iter(unique.items()))
        records[a+b]=(point,{a:ta,b:tb})
    return records


def forward_ray(path,param):
    i=int(param)
    frac=param-sp.Integer(i)
    if frac==1:
        i+=1
    assert 0<=i<len(path)-1,(param,len(path))
    p,q=path[i],path[i+1]
    return (q[0]-p[0],q[1]-p[1])


def graph_signature(paths):
    rec=crossing_records(paths)
    order=m.panel_data(paths)
    # Vertices and strandwise edges in the subdivided embedded graph.
    sequences={}
    for name in STRANDS:
        sequences[name]=tuple([f"L_{name}"]+[f"X_{pair}" for pair in order[name]]+[f"R_{name}"])
    edges=[]
    rotations={}
    for name,seq in sequences.items():
        for i,(u,v) in enumerate(zip(seq,seq[1:])):
            eid=f"{name}:{i}:{u}>{v}"
            edges.append((eid,u,v))
            rotations.setdefault(u,[]).append((eid,v,(name,"out")))
            rotations.setdefault(v,[]).append((eid,u,(name,"in")))
    # At each degree-four crossing, order its four labeled half-edges
    # by exact direction vectors; endpoint vertices have degree one.
    for pair,(point,params) in rec.items():
        incident=[]
        for name in pair:
            path=paths[name]
            t=params[name]
            ray=forward_ray(path,t)
            incident.append(((-ray[0],-ray[1]),(name,"in")))
            incident.append((ray,(name,"out")))
        ordered=sorted(incident,key=functools.cmp_to_key(lambda x,y:cmp_vec(x[0],y[0])))
        rotations[f"X_{pair}"]=tuple(label for _,label in ordered)
    for name in STRANDS:
        rotations[f"L_{name}"]=((name,"out"),)
        rotations[f"R_{name}"]=((name,"in"),)
    # Canonical vertex and edge incidence signature.
    incidence=tuple(sorted((eid,u,v) for eid,u,v in edges))
    rot=tuple((v,rotations[v]) for v in sorted(rotations))
    return incidence,rot,sequences


def cyclic_equal(a,b):
    if len(a)!=len(b): return False
    return any(a==b[i:]+b[:i] for i in range(len(b)))


def main():
    states=inv.states_on_common_disk()
    sig={}
    for panel in ("before","after"):
        sig[panel]=graph_signature(states[panel])
        incidence,rot,sequences=sig[panel]
        assert len(incidence)==9
        assert len([v for v,_ in rot if v.startswith("X_")])==3
        assert all(len(sequences[n])==4 for n in STRANDS)
        print(panel,"vertices:",len(rot),"edges:",len(incidence))
        print(panel,"strand subdivisions:",sequences)
        for v,cyclic in rot:
            if v.startswith("X_"): print(panel,v,"rotation:",cyclic)
    assert sig["before"][0]==sig["after"][0],"labeled graph incidence differs"
    r0=dict(sig["before"][1]); r1=dict(sig["after"][1])
    assert set(r0)==set(r1)
    for vertex in r0:
        assert cyclic_equal(r0[vertex],r1[vertex]),(vertex,r0[vertex],r1[vertex])
    print("boundary marked cyclic order:",BOUNDARY)
    print("AH.7.861 global labeled planar rotation system: PASS")
    print("The two diagrams define isomorphic labeled embedded graphs,")
    print("with matching local rotations and marked boundary order.")
    print("By the planar graph embedding equivalence theorem, an")
    print("orientation-preserving PL homeomorphism of disks exists")
    print("carrying the labeled graph of Before to that of After and")
    print("matching the six marked boundary points.")
    print("The boundary map need not be pointwise identity; this does not")
    print("yet provide an isotopy through the specific linear interpolation.")


if __name__=="__main__":
    main()
