#!/usr/bin/env python3
"""AH.7.834: exact semialgebraic reduction (CI-triggered revision) of a fixed-endpoint PL movie.

The two AH.833 polygonal states are given a common rational subdivision on
each strand. Corresponding subdivision vertices are linearly interpolated
in time. The six endpoints are fixed exactly. For every pair of strands
and every pair of moving segments, the four orientation determinants are
stored as exact degree-at-most-two polynomials in t.

This is a candidate movie and a finite event-polynomial reduction only.
It does NOT assert that the candidate is an isotopy: roots in (0,1) still
need isolation and geometric classification, including collinear events.
"""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "verificadores" / "tn_v_008_common_disk_transport.py"
spec = importlib.util.spec_from_file_location("transport", SOURCE)
transport = importlib.util.module_from_spec(spec)
spec.loader.exec_module(transport)


def evaluate(path, u):
    """Evaluate the equal-segment-parameter PL path at rational u in [0,1]."""
    if u == 1:
        return path[-1]
    scaled = u * (len(path) - 1)
    index = scaled.numerator // scaled.denominator
    local = scaled - index
    return transport.add(
        path[index],
        transport.mul(local, transport.sub(path[index + 1], path[index]))
    )


def common_subdivision(a, b):
    points = {Q(i, len(a)-1) for i in range(len(a))}
    points.update(Q(i, len(b)-1) for i in range(len(b)))
    return tuple(sorted(points))


def polynomial_orientation(a0, a1, b0, b1, c0, c1):
    """Coefficients of det(B(t)-A(t), C(t)-A(t)) for before/after positions."""
    u0 = transport.sub(b0, a0)
    u1 = transport.sub(transport.sub(b1, a1), u0)
    v0 = transport.sub(c0, a0)
    v1 = transport.sub(transport.sub(c1, a1), v0)
    return (
        transport.det(u0, v0),
        transport.det(u1, v0) + transport.det(u0, v1),
        transport.det(u1, v1),
    )


def moving_segments(points0, points1):
    return tuple(
        (points0[i], points0[i+1], points1[i], points1[i+1])
        for i in range(len(points0)-1)
    )


def main():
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

    total_polynomials = 0
    for name in transport.LABELS:
        p0, p1 = states["before"][name], states["after"][name]
        assert p0[0] == p1[0], (name, "initial endpoint differs")
        assert p0[-1] == p1[-1], (name, "terminal endpoint differs")
        knots = common_subdivision(p0, p1)
        q0 = tuple(evaluate(p0, u) for u in knots)
        q1 = tuple(evaluate(p1, u) for u in knots)
        assert q0[0] == q1[0] and q0[-1] == q1[-1]
        states["before"][name] = q0
        states["after"][name] = q1
        print(name, "common rational subdivision:", knots)
        print(name, "fixed endpoints:", q0[0], q0[-1])

    for a_name, b_name in (("A","B"),("A","C"),("B","C")):
        a0, a1 = states["before"][a_name], states["after"][a_name]
        b0, b1 = states["before"][b_name], states["after"][b_name]
        assert len(a0) == len(a1) and len(b0) == len(b1)
        for i in range(len(a0)-1):
            for j in range(len(b0)-1):
                # Orientations of each endpoint of one segment against
                # the other segment's two endpoints. A sign change can
                # occur only at a root of one of these exact polynomials.
                polys = (
                    polynomial_orientation(a0[i],a1[i],a0[i+1],a1[i+1],b0[j],b1[j]),
                    polynomial_orientation(a0[i],a1[i],a0[i+1],a1[i+1],b0[j+1],b1[j+1]),
                    polynomial_orientation(b0[j],b1[j],b0[j+1],b1[j+1],a0[i],a1[i]),
                    polynomial_orientation(b0[j],b1[j],b0[j+1],b1[j+1],a0[i+1],a1[i+1]),
                )
                total_polynomials += len(polys)
                assert all(len(poly)==3 for poly in polys)
        print(a_name+b_name, "moving segment pairs:", (len(a0)-1)*(len(b0)-1))

    print("AH.7.834 fixed-endpoint PL candidate: PASS")
    print("Exact event polynomials:", total_polynomials)
    print("All event determinants have rational coefficients and degree <= 2.")
    print("This is a semialgebraic reduction, not an isotopy certificate.")
    print("Next: isolate all roots in (0,1), classify simultaneous events,")
    print("and prove no forbidden intersection occurs between event times.")


if __name__ == "__main__":
    main()
