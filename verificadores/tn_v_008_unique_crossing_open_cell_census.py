#!/usr/bin/env python3
"""AH.7.886: exact unique-crossing census on every open cell of the PL movie."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
INC=ROOT/"verificadores"/"tn_v_008_self_intersection_event_incidence.py"
AUD=ROOT/"verificadores"/"tn_v_008_interstrand_crossing_audit.py"
spec=importlib.util.spec_from_file_location("incidence",INC)
inc=importlib.util.module_from_spec(spec); spec.loader.exec_module(inc)
spec=importlib.util.spec_from_file_location("audit",AUD)
audit=importlib.util.module_from_spec(spec); spec.loader.exec_module(audit)
inv=inc.inv; T=inc.T
PAIRS=(("A","B"),("A","C"),("B","C"))


def sub(a,b): return tuple(sp.cancel(x-y) for x,y in zip(a,b))
def add(a,b): return tuple(sp.cancel(x+y) for x,y in zip(a,b))
def scale(c,a): return tuple(sp.cancel(c*x) for x in a)
def det(a,b): return sp.cancel(a[0]*b[1]-a[1]*b[0])


def at_time(path0,path1,t):
    return tuple(tuple(sp.cancel(x0+t*(x1-x0)) for x0,x1 in zip(p,q))
                 for p,q in zip(path0,path1))


def proper_intersection(a,b,c,d):
    u=sub(b,a); v=sub(d,c); w=sub(c,a); den=det(u,v)
    if den==0:
        # A generic open cell should have no parallel-collinear segment pair.
        assert det(w,u)!=0, ("persistent collinearity in open cell",a,b,c,d)
        return None
    r=sp.cancel(det(w,v)/den); s=sp.cancel(det(w,u)/den)
    if 0<r<1 and 0<s<1:
        return add(a,scale(r,u))
    return None


def unique_crossings(states0,states1,t):
    counts={}
    for left,right in PAIRS:
        P=at_time(states0[left],states1[left],t)
        Q=at_time(states0[right],states1[right],t)
        points=[]
        for i,(a,b) in enumerate(zip(P,P[1:])):
            for j,(c,d) in enumerate(zip(Q,Q[1:])):
                x=proper_intersection(a,b,c,d)
                if x is not None:
                    x=tuple(sp.cancel(z) for z in x)
                    if x not in points: points.append(x)
        counts[(left,right)]=len(points)
    return counts


def event_cells(root_groups):
    cells=[]
    left=sp.Rational(0)
    for lo,hi,_ in root_groups:
        if left<lo: cells.append((left,lo,(left+lo)/2))
        left=max(left,hi)
    if left<1: cells.append((left,sp.Rational(1),(left+1)/2))
    return cells


def main():
    states=inv.states_on_common_disk()
    all_polys=[]
    for left,right in PAIRS:
        p0,p1=states["before"][left],states["after"][left]
        q0,q1=states["before"][right],states["after"][right]
        for i in range(len(p0)-1):
            for j in range(len(q0)-1):
                all_polys.extend((
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j]),
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j+1],q1[j+1]),
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i],p1[i]),
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i+1],p1[i+1]),
                ))
    roots,_=audit.root_groups(all_polys)
    cells=event_cells(roots)
    assert cells, "no open parameter cells were generated"
    baseline=None
    for k,(lo,hi,t) in enumerate(cells):
        counts=unique_crossings(states["before"],states["after"],t)
        print("OPEN_CELL",k,"interval", (lo,hi),"sample",t,"unique_crossings",counts)
        if baseline is None: baseline=counts
        else: assert counts==baseline, ("unique crossing census changes between open cells",k,baseline,counts)
    expected={pair:1 for pair in PAIRS}
    assert baseline==expected, ("unexpected generic crossing census",baseline,expected)
    print("AH.7.886 exact unique-crossing census: PASS")
    print("Distinct algebraic event times:",len(roots))
    print("Open parameter cells audited:",len(cells))
    print("Unique projected crossings per generic cell:",baseline)
    print("This certifies the generic-cell crossing census only; event-point")
    print("local types, over/under data and ambient extension remain separate.")
if __name__=="__main__": main()
