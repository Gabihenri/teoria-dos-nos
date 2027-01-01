#!/usr/bin/env python3
"""AH.7.835: exact isolation (workflow-triggered revision) of candidate-movie event roots.

Uses SymPy's exact rational polynomial arithmetic and real-root isolation.
It reports all roots in the open time interval, but does not by itself
classify whether each root is a permitted crossing, tangency, or degeneracy.
"""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import xml.etree.ElementTree as ET
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "verificadores" / "tn_v_008_common_disk_transport.py"
spec = importlib.util.spec_from_file_location("transport", SOURCE)
tr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tr)


def evaluate(path, u):
    if u == 1:
        return path[-1]
    scaled = u * (len(path) - 1)
    index = scaled.numerator // scaled.denominator
    local = scaled - index
    return tr.add(path[index], tr.mul(local, tr.sub(path[index + 1], path[index])))


def common_subdivision(a, b):
    return tuple(sorted({Q(i, len(a)-1) for i in range(len(a))} |
                        {Q(i, len(b)-1) for i in range(len(b))}))


def orient_poly(a0, a1, b0, b1, c0, c1):
    u0, u1 = tr.sub(b0, a0), tr.sub(b1, a1)
    v0, v1 = tr.sub(c0, a0), tr.sub(c1, a1)
    return (
        tr.det(u0, v0),
        tr.det(u1, v0) + tr.det(u0, v1),
        tr.det(u1, v1),
    )


def to_sympy(coefficients):
    c0, c1, c2 = coefficients
    return sp.Poly(sp.Rational(c2.numerator,c2.denominator)*sp.Symbol("t")**2
                   + sp.Rational(c1.numerator,c1.denominator)*sp.Symbol("t")
                   + sp.Rational(c0.numerator,c0.denominator), sp.Symbol("t"))


def main():
    root = ET.parse(ROOT / "diagramas" / "reidemeister-III.svg").getroot()
    model = tuple((Q(x),Q(y)) for x,y in tr.MODEL)
    states = {}
    for panel in ("before","after"):
        poly = tuple((Q(x),Q(y)) for x,y in tr.POLYGONS[panel])
        center = tuple(Q(x) for x in tr.CENTERS[panel])
        states[panel] = {
            n: tr.transport_path(tr.parse_path(root,f"riii-{panel}-{n}"),
                                 poly,center,model)
            for n in tr.LABELS
        }

    event_count = 0
    root_count = 0
    irrational_count = 0
    max_degree = 0
    examples = []
    t = sp.Symbol("t")
    for name in tr.LABELS:
        p0,p1=states["before"][name],states["after"][name]
        knots=common_subdivision(p0,p1)
        states["before"][name]=tuple(evaluate(p0,u) for u in knots)
        states["after"][name]=tuple(evaluate(p1,u) for u in knots)
        assert states["before"][name][0] == states["after"][name][0]
        assert states["before"][name][-1] == states["after"][name][-1]

    for an,bn in (("A","B"),("A","C"),("B","C")):
        a0,a1=states["before"][an],states["after"][an]
        b0,b1=states["before"][bn],states["after"][bn]
        for i in range(len(a0)-1):
            for j in range(len(b0)-1):
                polys=(
                    orient_poly(a0[i],a1[i],a0[i+1],a1[i+1],b0[j],b1[j]),
                    orient_poly(a0[i],a1[i],a0[i+1],a1[i+1],b0[j+1],b1[j+1]),
                    orient_poly(b0[j],b1[j],b0[j+1],b1[j+1],a0[i],a1[i]),
                    orient_poly(b0[j],b1[j],b0[j+1],b1[j+1],a0[i+1],a1[i+1]),
                )
                for coeffs in polys:
                    poly=to_sympy(coeffs)
                    if poly.is_zero:
                        event_count+=1
                        examples.append((an+bn,i,j,"identically-zero orientation"))
                        continue
                    degree=poly.degree()
                    max_degree=max(max_degree,degree)
                    event_count+=1
                    intervals=sp.polys.polytools.intervals(poly,eps=sp.Rational(1,10**10))
                    for (lohi,multiplicity) in intervals:
                        lo,hi=lohi
                        if hi <= 0 or lo >= 1:
                            continue
                        root_count+=multiplicity
                        if lo != hi:
                            irrational_count+=multiplicity
                        if len(examples)<12:
                            examples.append((an+bn,i,j,str((lo,hi)),multiplicity))

    print("AH.7.835 exact root isolation: PASS")
    print("Orientation event polynomials:",event_count)
    print("Maximum polynomial degree:",max_degree)
    print("Real roots in open interval (0,1), counted with multiplicity:",root_count)
    print("Non-rational isolating intervals:",irrational_count)
    print("Representative isolated events:",examples)
    print("Interpretation pending: roots are event candidates, not automatically")
    print("forbidden crossings. Collinear and simultaneous events require classification.")


if __name__ == "__main__":
    main()
