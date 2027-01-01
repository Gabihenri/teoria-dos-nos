#!/usr/bin/env python3
"""AH.7.858: exact spatial lift and adjacent-segment regularity audit."""
from pathlib import Path
import importlib.util
import runpy
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
INC=ROOT/"verificadores"/"tn_v_008_self_intersection_event_incidence.py"
COVER=ROOT/"verificadores"/"tn_v_008_root_separation_coverage.py"
EVENT=ROOT/"verificadores"/"tn_v_008_self_intersection_event_incidence.py"
spec=importlib.util.spec_from_file_location("incidence",INC)
inc=importlib.util.module_from_spec(spec); spec.loader.exec_module(inc)
inv=inc.inv; T=inc.T; sign_at_root=inc.previous.sign_at_root


def moving(p0,p1):
    return tuple(sp.Rational(a.numerator,a.denominator)+T*sp.Rational((b-a).numerator,(b-a).denominator)
                 for a,b in zip(p0,p1))


def dot(u,v):
    return sp.Poly(sum(u[k]*v[k] for k in range(2)),T)


def cross(u,v):
    return sp.Poly(u[0]*v[1]-u[1]*v[0],T)


def main():
    # Re-run the exact same-strand nonadjacent-segment coverage and
    # algebraic event-time incidence certificates as prerequisite checks.
    print("PREREQUISITE AH.853 — exact nonadjacent self-intersection coverage")
    runpy.run_path(str(COVER),run_name="__main__")
    print("PREREQUISITE AH.851 — exact algebraic self-event incidence")
    runpy.run_path(str(EVENT),run_name="__main__")

    states=inv.states_on_common_disk()
    adjacent_pairs=0; collinear_events=0; bad_folds=0; degenerate_events=0
    for name in inv.transport.LABELS:
        p0,p1=states["before"][name],states["after"][name]
        moving_points=[moving(a,b) for a,b in zip(p0,p1)]
        for i in range(len(moving_points)-2):
            adjacent_pairs+=1
            u=tuple(moving_points[i+1][k]-moving_points[i][k] for k in range(2))
            v=tuple(moving_points[i+2][k]-moving_points[i+1][k] for k in range(2))
            cp=cross(u,v); dp=dot(u,v)
            lu=dot(u,u); lv=dot(v,v)
            assert not lu.is_zero and not lv.is_zero, ("persistent zero segment",name,i)
            for t in (sp.Rational(0),sp.Rational(1)):
                assert lu.eval(t)>0 and lv.eval(t)>0, ("degenerate endpoint segment",name,i,t)
                if cp.eval(t)==0:
                    collinear_events+=1
                    if dp.eval(t)<=0: bad_folds+=1
            if cp.is_zero:
                # Persistent collinearity is safe only when both segments
                # point in the same direction for all t.
                for t in (sp.Rational(0),sp.Rational(1),sp.Rational(1,2)):
                    if dp.eval(t)<=0: bad_folds+=1
                continue
            for (lo,hi),mult in cp.intervals(eps=sp.Rational(1,10**20)):
                lo,hi=map(sp.Rational,(lo,hi))
                if hi<=0 or lo>=1: continue
                collinear_events+=1
                interval=(lo,hi)
                if sign_at_root(lu,cp,interval)==0 or sign_at_root(lv,cp,interval)==0:
                    degenerate_events+=1
                if sign_at_root(dp,cp,interval)<=0:
                    bad_folds+=1
    assert bad_folds==0,("adjacent PL segments fold back/overlap",bad_folds)
    assert degenerate_events==0,("zero-length segment at adjacent event",degenerate_events)

    heights={"A":sp.Rational(2),"B":sp.Rational(1),"C":sp.Rational(0)}
    for a,b in (("A","B"),("A","C"),("B","C")):
        assert heights[a]>heights[b]
    print("AH.7.858 spatial lift: PASS")
    print("Adjacent segment pairs audited:",adjacent_pairs)
    print("Collinearity instants/endpoint checks:",collinear_events)
    print("Adjacent fold-back or overlap events:",bad_folds)
    print("Zero-length segment events:",degenerate_events)
    print("Constant strand heights:",heights)
    print("Strict over/under order certified for all t: A > B > C.")
    print("Together with AH.851/AH.853, the candidate is a continuous")
    print("family of pairwise disjoint embedded polygonal arcs in R^3.")
    print("By isotopy extension for compact 1-manifolds, this gives an")
    print("ambient isotopy of the embedded tangle, fixing its six endpoints.")
    print("Scope: the explicit lifted PL candidate only; no claim beyond TN-V-008.")


if __name__=="__main__":
    main()
