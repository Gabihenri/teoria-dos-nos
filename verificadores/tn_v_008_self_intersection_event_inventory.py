#!/usr/bin/env python3
"""AH.7.849: exact event inventory for self-intersections of the linear PL movie."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "verificadores" / "tn_v_008_semialgebraic_candidate.py"
spec = importlib.util.spec_from_file_location("candidate", SOURCE)
candidate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)
transport = candidate.transport
T = sp.symbols("t")


def states_on_common_disk():
    import xml.etree.ElementTree as ET
    root = ET.parse(ROOT / "diagramas" / "reidemeister-III.svg").getroot()
    model = tuple((Q(x), Q(y)) for x, y in transport.MODEL)
    states = {}
    for panel in ("before", "after"):
        poly = tuple((Q(x), Q(y)) for x, y in transport.POLYGONS[panel])
        center = tuple(Q(x) for x in transport.CENTERS[panel])
        paths = {
            name: transport.transport_path(
                transport.parse_path(root, f"riii-{panel}-{name}"),
                poly, center, model
            )
            for name in transport.LABELS
        }
        states[panel] = paths
    for name in transport.LABELS:
        p0, p1 = states["before"][name], states["after"][name]
        knots = candidate.common_subdivision(p0, p1)
        states["before"][name] = tuple(candidate.evaluate(p0, u) for u in knots)
        states["after"][name] = tuple(candidate.evaluate(p1, u) for u in knots)
    return states


def poly_expr(coeffs):
    return sp.Poly(sum(sp.Rational(c.numerator, c.denominator)*T**i
                       for i, c in enumerate(coeffs)), T)


def moving_point(p0, p1):
    return tuple((sp.Rational(a.numerator,a.denominator)
                  + T*sp.Rational((b-a).numerator,(b-a).denominator))
                 for a,b in zip(p0,p1))


def orient_poly(a0,a1,b0,b1,c0,c1):
    return poly_expr(candidate.polynomial_orientation(a0,a1,b0,b1,c0,c1))


def segment_hit(a,b,c,d):
    def sub(p,q): return (p[0]-q[0],p[1]-q[1])
    def det(p,q): return p[0]*q[1]-p[1]*q[0]
    r,s=sub(b,a),sub(d,c)
    den=det(r,s)
    if den == 0: return False
    ca=sub(c,a)
    u=det(ca,s)/den
    v=det(ca,r)/den
    return 0 <= u <= 1 and 0 <= v <= 1


def at_time(p0,p1,t):
    return tuple(a+t*(b-a) for a,b in zip(p0,p1))


def main():
    states=states_on_common_disk()
    records=[]
    all_events=set()
    for name in transport.LABELS:
        p0,p1=states["before"][name],states["after"][name]
        m=len(p0)-1
        for i in range(m):
            for j in range(i+2,m):
                # Nonadjacent segments only; adjacent segments share their
                # prescribed common vertex throughout the movie.
                A0,A1=p0[i],p1[i]
                B0,B1=p0[i+1],p1[i+1]
                C0,C1=p0[j],p1[j]
                D0,D1=p0[j+1],p1[j+1]
                polys=(
                    orient_poly(A0,A1,B0,B1,C0,C1),
                    orient_poly(A0,A1,B0,B1,D0,D1),
                    orient_poly(C0,C1,D0,D1,A0,A1),
                    orient_poly(C0,C1,D0,D1,B0,B1),
                )
                for poly in polys:
                    if poly.is_zero: continue
                    for interval,mult in poly.intervals(eps=sp.Rational(1,10**12)):
                        (lo,hi)=interval
                        if hi <= 0 or lo >= 1: continue
                        all_events.add((name,i,j,tuple(map(str,interval)),mult))
                records.append((name,i,j,polys,(A0,A1,B0,B1,C0,C1,D0,D1)))

    # Exact rational samples in every cell cut out by all isolated event
    # intervals. This is a diagnostic of the candidate, not a root-time proof.
    intervals=sorted({(sp.Rational(x[3][0]),sp.Rational(x[3][1]))
                      for x in all_events})
    cuts=[sp.Rational(0)]
    for lo,hi in intervals:
        if lo>cuts[-1]: cuts.append(lo)
        if hi>cuts[-1]: cuts.append(hi)
    if cuts[-1] != 1: cuts.append(sp.Rational(1))
    samples=[]
    for a,b in zip(cuts,cuts[1:]):
        if a < b: samples.append((a+b)/2)
    failures=[]
    for t in samples:
        q=Q(int(t.p),int(t.q))
        for name,i,j,polys,pts in records:
            A0,A1,B0,B1,C0,C1,D0,D1=pts
            a,b=at_time(A0,A1,q),at_time(B0,B1,q)
            c,d=at_time(C0,C1,q),at_time(D0,D1,q)
            if segment_hit(a,b,c,d):
                failures.append((name,i,j,str(t)))
    print("AH.7.849 same-strand self-intersection event inventory: PASS")
    print("Nonadjacent moving segment pairs:",len(records))
    print("Distinct isolated orientation-event intervals:",len(intervals))
    print("Rational complementary-cell samples:",len(samples))
    print("Proper self-intersections at rational cell samples:",len(failures))
    assert not failures, failures[:10]
    print("No nonadjacent same-strand segment intersection at the tested rational cell samples.")
    print("Limitation: algebraic event instants are not yet classified,")
    print("and the event inventory is not an isotopy certificate.")

if __name__ == "__main__":
    main()
