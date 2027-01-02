#!/usr/bin/env python3
"""AH.7.837 exact algebraic (CI-triggered revision) event classifier."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import xml.etree.ElementTree as ET
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_common_disk_transport.py"
spec=importlib.util.spec_from_file_location("transport",SOURCE)
tr=importlib.util.module_from_spec(spec);spec.loader.exec_module(tr)
t=sp.Symbol("t")
def evpath(path,u):
    if u==1:return path[-1]
    z=u*(len(path)-1);i=z.numerator//z.denominator;s=z-i
    return tr.add(path[i],tr.mul(s,tr.sub(path[i+1],path[i])))
def common(a,b):
    return tuple(sorted({Q(i,len(a)-1) for i in range(len(a))}|{Q(i,len(b)-1) for i in range(len(b))}))
def orient(a0,a1,b0,b1,c0,c1):
    u0,u1=tr.sub(b0,a0),tr.sub(b1,a1);v0,v1=tr.sub(c0,a0),tr.sub(c1,a1)
    return (tr.det(u0,v0),tr.det(u1,v0)+tr.det(u0,v1),tr.det(u1,v1))
def poly(c):
    c0,c1,c2=c
    return sp.Poly(sp.Rational(c2.numerator,c2.denominator)*t**2+sp.Rational(c1.numerator,c1.denominator)*t+sp.Rational(c0.numerator,c0.denominator),t)
def states():
    root=ET.parse(ROOT/"diagramas"/"reidemeister-III.svg").getroot()
    model=tuple((Q(x),Q(y)) for x,y in tr.MODEL);s={}
    for panel in ("before","after"):
        boundary=tuple((Q(x),Q(y)) for x,y in tr.POLYGONS[panel]);center=tuple(Q(x) for x in tr.CENTERS[panel])
        s[panel]={n:tr.transport_path(tr.parse_path(root,f"riii-{panel}-{n}"),boundary,center,model) for n in tr.LABELS}
    for n in tr.LABELS:
        a,b=s["before"][n],s["after"][n];knots=common(a,b)
        s["before"][n]=tuple(evpath(a,u) for u in knots);s["after"][n]=tuple(evpath(b,u) for u in knots)
        assert s["before"][n][0]==s["after"][n][0] and s["before"][n][-1]==s["after"][n][-1]
    return s
def interval_add(a,b):return (a[0]+b[0],a[1]+b[1])
def interval_mul(a,b):
    z=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]);return (min(z),max(z))
def interval_eval(p,iv):
    out=(Q(0),Q(0))
    # Horner evaluation must consume coefficients from highest to lowest degree.
    # Reversing all_coeffs() evaluates the reversed polynomial and can flip signs.
    for c in p.all_coeffs():
        coeff=Q(int(c.p),int(c.q))
        out=interval_add(interval_mul(out,iv),(coeff,coeff))
    return out
def root_intervals(p,eps):
    out=[]
    for (lohi,mult) in sp.polys.polytools.intervals(p,eps=eps):
        lo,hi=lohi
        if hi>0 and lo<1 and max(lo,sp.Rational(0))<min(hi,sp.Rational(1)):
            out.append((max(lo,sp.Rational(0)),min(hi,sp.Rational(1)),mult))
    return out
def sign_at_root(source,iv,target):
    lo,hi=iv
    if target.is_zero:return 0
    g=sp.gcd(source,target)
    if g.degree()>0:
        for gl,gh,_ in root_intervals(g,sp.Rational(1,10**28)):
            if gl<=hi and gh>=lo:return 0
    for power in range(24,180,8):
        refined=root_intervals(source,sp.Rational(1,10**power))
        candidates=[(a,b) for a,b,_ in refined if not (b<lo or a>hi)]
        if candidates:lo,hi=candidates[0]
        val=interval_eval(target,(Q(int(lo.p),int(lo.q)),Q(int(hi.p),int(hi.q))))
        if val[0]>0:return 1
        if val[1]<0:return -1
    raise AssertionError(("uncertified sign",source,target,iv))
def main():
    s=states();polys={}
    for an,bn in (("A","B"),("A","C"),("B","C")):
        a0,a1=s["before"][an],s["after"][an];b0,b1=s["before"][bn],s["after"][bn]
        for i in range(len(a0)-1):
            for j in range(len(b0)-1):
                polys[(an+bn,i,j)]=(
                    poly(orient(a0[i],a1[i],a0[i+1],a1[i+1],b0[j],b1[j])),
                    poly(orient(a0[i],a1[i],a0[i+1],a1[i+1],b0[j+1],b1[j+1])),
                    poly(orient(b0[j],b1[j],b0[j+1],b1[j+1],a0[i],a1[i])),
                    poly(orient(b0[j],b1[j],b0[j+1],b1[j+1],a0[i+1],a1[i+1])))
    records=[]
    for key,pp in polys.items():
        for source in pp:
            if source.is_zero:continue
            for lo,hi,mult in root_intervals(source,sp.Rational(1,10**24)):
                signs=tuple(sign_at_root(source,(lo,hi),target) for target in pp)
                proper=signs[0]*signs[1]<0 and signs[2]*signs[3]<0
                kind=("proper-intersection-at-event" if proper else
                      "orientation-zero-event-needs-finite-segment-test" if 0 in signs else
                      "no-finite-segment-intersection")
                records.append((key,str((lo,hi)),mult,signs,kind))
    counts={}
    for r in records:counts[r[-1]]=counts.get(r[-1],0)+1
    print("AH.7.837 algebraic event classification: PASS")
    print("Algebraic root records classified:",len(records))
    print("Classification counts:",counts)
    print("Representative classifications:")
    for r in records[:16]:print(r)
    print("A zero orientation is only a candidate event; finite-segment incidence is not inferred.")
    print("Exact rational interval signs; no floating point used.")
    print("Global simultaneous-event compatibility and spatial height lift remain open.")
if __name__=="__main__":main()
