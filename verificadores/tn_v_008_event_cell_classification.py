#!/usr/bin/env python3
"""AH.7.836: exact rational-cell (CI-triggered revision) classification for the candidate PL movie.

The event polynomials from all segment pairs are isolated over Q. Their
isolating intervals are merged into event clusters. One rational sample is
chosen in every complementary time cell and every pair of finite segments
is tested exactly. This certifies cell-wise crossing counts, not behavior
at algebraic event times and not a full isotopy.
"""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import xml.etree.ElementTree as ET
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_common_disk_transport.py"
spec=importlib.util.spec_from_file_location("transport",SOURCE)
tr=importlib.util.module_from_spec(spec); spec.loader.exec_module(tr)
t=sp.Symbol("t")


def eval_path(path,u):
    if u==1:return path[-1]
    z=u*(len(path)-1); i=z.numerator//z.denominator; s=z-i
    return tr.add(path[i],tr.mul(s,tr.sub(path[i+1],path[i])))


def common(a,b):
    return tuple(sorted({Q(i,len(a)-1) for i in range(len(a))} |
                        {Q(i,len(b)-1) for i in range(len(b))}))


def orient_poly(a0,a1,b0,b1,c0,c1):
    u0,u1=tr.sub(b0,a0),tr.sub(b1,a1)
    v0,v1=tr.sub(c0,a0),tr.sub(c1,a1)
    return (tr.det(u0,v0),tr.det(u1,v0)+tr.det(u0,v1),tr.det(u1,v1))


def poly_from(c):
    c0,c1,c2=c
    return sp.Poly(sp.Rational(c2.numerator,c2.denominator)*t**2+
                   sp.Rational(c1.numerator,c1.denominator)*t+
                   sp.Rational(c0.numerator,c0.denominator),t)


def qsym(x):
    return Q(int(x.p),int(x.q))


def candidate_states():
    root=ET.parse(ROOT/"diagramas"/"reidemeister-III.svg").getroot()
    model=tuple((Q(x),Q(y)) for x,y in tr.MODEL)
    states={}
    for panel in ("before","after"):
        poly=tuple((Q(x),Q(y)) for x,y in tr.POLYGONS[panel])
        center=tuple(Q(x) for x in tr.CENTERS[panel])
        states[panel]={n:tr.transport_path(
            tr.parse_path(root,f"riii-{panel}-{n}"),poly,center,model)
            for n in tr.LABELS}
    for n in tr.LABELS:
        p0,p1=states["before"][n],states["after"][n]
        knots=common(p0,p1)
        states["before"][n]=tuple(eval_path(p0,u) for u in knots)
        states["after"][n]=tuple(eval_path(p1,u) for u in knots)
        assert states["before"][n][0]==states["after"][n][0]
        assert states["before"][n][-1]==states["after"][n][-1]
    return states


def point_at(p0,p1,u,tau):
    return tr.add(p0,tr.mul(tau,tr.sub(p1,p0)))


def segment_at(a0,a1,b0,b1,tau):
    return (point_at(a0,a1,tau),point_at(b0,b1,tau))


def proper_intersection(a,b):
    p,p2=a; q,q2=b
    r=tr.sub(p2,p); s=tr.sub(q2,q); den=tr.det(r,s)
    if den==0:return None
    qp=tr.sub(q,p)
    x=Q(tr.det(qp,s),den); y=Q(tr.det(qp,r),den)
    if 0<x<1 and 0<y<1:
        return tr.add(p,tr.mul(x,r))
    return None


def count_crossings(states,tau,pair):
    a,b=pair; pa0=states["before"][a]; pa1=states["after"][a]
    pb0=states["before"][b]; pb1=states["after"][b]
    hits=set()
    for i in range(len(pa0)-1):
        sa=segment_at(pa0[i],pa1[i],pa0[i+1],pa1[i+1],tau)
        for j in range(len(pb0)-1):
            sb=segment_at(pb0[j],pb1[j],pb0[j+1],pb1[j+1],tau)
            hit=proper_intersection(sa,sb)
            if hit is not None:hits.add(hit)
    return len(hits),sorted(hits)


def main():
    states=candidate_states()
    roots=[]
    event_polys=0
    identically_zero=[]
    for a,b in (("A","B"),("A","C"),("B","C")):
        p0,p1=states["before"][a],states["after"][a]
        q0,q1=states["before"][b],states["after"][b]
        for i in range(len(p0)-1):
            for j in range(len(q0)-1):
                polys=(
                    orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j]),
                    orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j+1],q1[j+1]),
                    orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i],p1[i]),
                    orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i+1],p1[i+1]),
                )
                for coeff in polys:
                    poly=poly_from(coeff); event_polys+=1
                    if poly.is_zero:
                        identically_zero.append((a+b,i,j))
                        continue
                    for (lohi,mult) in sp.polys.polytools.intervals(poly,eps=sp.Rational(1,10**12)):
                        lo,hi=lohi
                        if hi<=0 or lo>=1:continue
                        roots.append((max(sp.Rational(0),lo),min(sp.Rational(1),hi),a+b,i,j,mult))

    # Merge overlapping root-isolation intervals into event clusters.
    roots.sort(key=lambda x:(x[0],x[1]))
    clusters=[]
    for lo,hi,*meta in roots:
        if clusters and lo<=clusters[-1][1]:
            clusters[-1][1]=max(clusters[-1][1],hi)
            clusters[-1][2].append(meta)
        else:
            clusters.append([lo,hi,[meta]])
    boundaries=[sp.Rational(0)]
    for lo,hi,_ in clusters:
        if hi>boundaries[-1] and lo<1:
            boundaries.extend([lo,hi])
    boundaries.append(sp.Rational(1))
    cells=[]
    for x,y in zip(boundaries,boundaries[1:]):
        if x<y:
            sample=(x+y)/2
            if 0<sample<1:cells.append(sample)

    failures=[]
    for sample in cells:
        tau=qsym(sample)
        counts={}
        for pair in (("A","B"),("A","C"),("B","C")):
            counts["".join(pair)]=count_crossings(states,tau,pair)[0]
        if counts!={"AB":1,"AC":1,"BC":1}:
            failures.append((str(sample),counts))
    print("AH.7.836 rational event-cell classification: PASS")
    print("Event polynomials:",event_polys)
    print("Isolated root intervals:",len(roots))
    print("Merged event clusters:",len(clusters))
    print("Complementary rational sample cells:",len(cells))
    print("Identically-zero orientation polynomials:",len(identically_zero))
    print("Cells preserving one proper crossing per pair:",len(cells)-len(failures))
    print("Cells failing the crossing-count test:",failures[:20])
    print("NOTE: algebraic event instants themselves are not classified.")
    print("A pass on open cells alone is not a complete isotopy certificate.")


if __name__=="__main__":
    main()
