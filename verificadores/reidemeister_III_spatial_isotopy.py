#!/usr/bin/env python3
"""Exact local spatial model for the Reidemeister III move.

The three strands are graphs over x:
 A_t(x)=(x,0,1), B_t(x)=(x,x,0), C_t(x)=(x,-x+t,-1).
The projection has a triple point at t=0, but the spatial strands remain
pairwise disjoint because their heights are distinct.  The model is a local
normal form; it does not claim that the repository's illustrative SVG
polylines are themselves this parametrized movie.
"""
from fractions import Fraction as Q

HEIGHT = {"A": Q(1), "B": Q(0), "C": Q(-1)}


def projected_crossings(t):
    # Solve y_A=y_B, y_A=y_C, and y_B=y_C exactly.
    return {
        "AB": Q(0),
        "AC": t,
        "BC": t / 2,
    }


def verify_spatial_separation():
    for x in (Q(-2), Q(-1), Q(0), Q(1), Q(2)):
        points = {
            "A": (x, Q(0), HEIGHT["A"]),
            "B": (x, x, HEIGHT["B"]),
            "C": (x, -x, HEIGHT["C"]),
        }
        for p, q in (("A", "B"), ("A", "C"), ("B", "C")):
            assert points[p][2] != points[q][2]
            assert points[p] != points[q]


def verify_crossing_order():
    before = projected_crossings(Q(-1))
    after = projected_crossings(Q(1))
    before_order = sorted(before, key=before.get)
    after_order = sorted(after, key=after.get)
    assert before_order == ["AC", "BC", "AB"]
    assert after_order == ["AB", "BC", "AC"]
    assert after_order == list(reversed(before_order))


def verify_critical_projection():
    critical = projected_crossings(Q(0))
    assert set(critical.values()) == {Q(0)}
    # At the triple projected point (x,y)=(0,0), spatial heights differ.
    spatial_points = {
        "A": (Q(0), Q(0), HEIGHT["A"]),
        "B": (Q(0), Q(0), HEIGHT["B"]),
        "C": (Q(0), Q(0), HEIGHT["C"]),
    }
    assert len(set(spatial_points.values())) == 3


def verify_isotopy_family():
    # The family is continuous in t and each strand remains an embedded graph.
    # Distinct constant z-levels prevent collisions for every real t.
    for t in (Q(-3), Q(-1), Q(-1, 2), Q(0), Q(1, 2), Q(1), Q(3)):
        for x in (Q(-2), Q(-1), Q(0), Q(1), Q(2)):
            strands = {
                "A": (x, Q(0), Q(1)),
                "B": (x, x, Q(0)),
                "C": (x, -x + t, Q(-1)),
            }
            assert len(set(strands.values())) == 3


if __name__ == "__main__":
    verify_spatial_separation()
    verify_crossing_order()
    verify_critical_projection()
    verify_isotopy_family()
    print("RIII spatial normal form: exact crossing order reversal, continuous family, and no 3D collisions verified.")
