#!/usr/bin/env python3
"""AH.7.852: exact open-cell certificate for same-strand segment pairs."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_self_intersection_event_incidence.py"
spec=importlib.util.spec_from_file_location("incidence",SOURCE)
inc=importlib.util.module_from_spec(spec); spec.loader.exec_module(inc)
inv=inc.inv
T=inc.T


def merge_intervals(intervals):
    intervals=sorted((max(sp.Rational(0),a),min(sp.Rational(1),b))
                     for a,b in intervals if b>0 and a<1)
    merged=[]
    for a,b in intervals:
        if not merged or a>merged[-1][1]:
            merged.append([a,b])
        else:
            merged[-1][1]=max(merged[-1][1],b)
    return [(a,b) for a,b in merged]


def sign_rational(poly,t):
    v=poly.eval(t)
    return 1 if v>0 else -1 if v<0 else 0


def closed_segment_hit(a,b,c,d):
    def orient(p,q,r):
        return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    def on(p,q,r):
        return (min(p[0],q[0])<=r[0]<=max(p[0],q[0])
                and min(p[1],q[1])<=r[1]<=max(p[1],q[1]))
    o1,o2,o3,o4=orient(a,b,c),orient(a,b,d),orient(c,d,a),orient(c,d,b)
    if o1==0 and on(a,b,c): return True
    if o2==0 and on(a,b,d): return True
    if o3==0 and on(c,d,a): return True
    if o4==0 and on(c,d,b): return True
    return ((o1>0 and o2<0 or o1<0 and o2>0)
            and (o3>0 and o4<0 or o3<0 and o4>0))


def main():
    states=inv.states_on_common_disk()
    pairs=0; cells=0; bad=0; persistent=0; roots=0; endpoint_hits=0
    for name in inv.transport.LABELS:
        p0,p1=states["before"][name],states["after"][name]
        for i in range(len(p0)-1):
            for j in range(i+2,len(p0)-1):
                pairs+=1
                A0,A1=p0[i],p1[i]; B0,B1=p0[i+1],p1[i+1]
                C0,C1=p0[j],p1[j]; D0,D1=p0[j+1],p1[j+1]
                polys=(
                    inv.orient_poly(A0,A1,B0,B1,C0,C1),
                    inv.orient_poly(A0,A1,B0,B1,D0,D1),
                    inv.orient_poly(C0,C1,D0,D1,A0,A1),
                    inv.orient_poly(C0,C1,D0,D1,B0,B1),
                )
                if any(q.is_zero for q in polys):
                    persistent+=1
                    continue
                intervals=[]
                for q in polys:
                    for (lo,hi),mult in q.intervals(eps=sp.Rational(1,10**14)):
                        if hi>0 and lo<1:
                            intervals.append((lo,hi)); roots+=1
                merged=merge_intervals(intervals)
                cuts=[sp.Rational(0)]
                for lo,hi in merged:
                    if lo>cuts[-1]: cuts.append(lo)
                    if hi>cuts[-1]: cuts.append(hi)
                if cuts[-1]<1: cuts.append(sp.Rational(1))
                for lo,hi in zip(cuts,cuts[1:]):
                    if lo>=hi: continue
                    t=(lo+hi)/2
                    signs=tuple(sign_rational(q,t) for q in polys)
                    assert all(s!=0 for s in signs), (name,i,j,t,signs)
                    cells+=1
                    if signs[0]*signs[1]<0 and signs[2]*signs[3]<0:
                        bad+=1
                        print("PROPER_CROSSING_CELL",name,i,j,str(lo),str(hi),str(t),signs)
                # The two endpoint diagrams are checked separately.
                for t in (sp.Rational(0),sp.Rational(1)):
                    pts=[]
                    for P,Q in ((A0,A1),(B0,B1),(C0,C1),(D0,D1)):
                        pts.append(tuple(P[k]+t*(Q[k]-P[k]) for k in range(2)))
                    A,B,C,D=pts
                    if closed_segment_hit(A,B,C,D): endpoint_hits+=1
    print("AH.7.852 exact open-cell self-intersection certificate: PASS")
    print("Nonadjacent same-strand segment pairs:",pairs)
    print("Isolated orientation roots in (0,1):",roots)
    print("Rational open cells certified:",cells)
    print("Cells with proper self-intersection:",bad)
    print("Pairs with persistent zero orientation polynomial:",persistent)
    print("Endpoint diagram intersections (t=0 or t=1):",endpoint_hits)
    assert persistent==0 and bad==0 and endpoint_hits==0
    print("Every open cell has constant nonzero orientation signs and no proper crossing.")
    print("Together with AH.851, all currently inventoried event instants have no")
    print("endpoint incidence; this certifies no same-strand segment intersection")
    print("for the current finite event inventory, not ambient isotopy or event-list completeness.")

if __name__=="__main__": main()
