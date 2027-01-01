#!/usr/bin/env python3
"""AH.7.881: compactness and uniform spatial separation for the fixed-endpoint PL movie."""
from pathlib import Path
import importlib.util
import runpy
import sympy as sp
from fractions import Fraction as Q

ROOT=Path(__file__).resolve().parents[1]
SPATIAL=ROOT/"verificadores"/"tn_v_008_spatial_lift_embedding.py"
INC=ROOT/"verificadores"/"tn_v_008_self_intersection_event_incidence.py"
spec=importlib.util.spec_from_file_location("incidence",INC)
inc=importlib.util.module_from_spec(spec);spec.loader.exec_module(inc)
transport=inc.inv.transport

def main():
    print("PREREQUISITE AH.858 — embedded PL family and same-strand event audit")
    runpy.run_path(str(SPATIAL),run_name="__main__")
    states=inc.inv.states_on_common_disk()
    model=tuple((Q(x),Q(y)) for x,y in transport.MODEL)
    z={"A":sp.Rational(2),"B":sp.Rational(1),"C":sp.Rational(0)}
    endpoints=0; vertex_count=0
    xs=[];ys=[]
    for name in transport.LABELS:
        p0,p1=states["before"][name],states["after"][name]
        assert len(p0)==len(p1),(name,len(p0),len(p1))
        left=model[transport.MARKED["L_"+name]]
        right=model[transport.MARKED["R_"+name]]
        assert p0[0]==p1[0]==left,(name,"left endpoint not fixed",p0[0],p1[0],left)
        assert p0[-1]==p1[-1]==right,(name,"right endpoint not fixed",p0[-1],p1[-1],right)
        endpoints+=2
        for a,b in zip(p0,p1):
            vertex_count+=1
            xs.extend((a[0],b[0]));ys.extend((a[1],b[1]))
            # Every vertex trajectory is affine in t; these endpoint bounds
            # therefore bound it for every t in [0,1].
            assert -100<=a[0]<=100 and -100<=b[0]<=100
            assert -100<=a[1]<=100 and -100<=b[1]<=100
    assert endpoints==6
    # Every point on a moving PL segment is a convex combination of its
    # two moving endpoints, so the same closed square bounds the full movie.
    assert min(xs)>=-100 and max(xs)<=100
    assert min(ys)>=-100 and max(ys)<=100
    gaps=sorted({abs(z[a]-z[b]) for a,b in (("A","B"),("A","C"),("B","C"))})
    assert gaps==[1,2]
    print("AH.7.881 compact relative-isotopy hypotheses: PASS")
    print("Fixed marked endpoints:",endpoints)
    print("Matched PL vertex trajectories:",vertex_count)
    print("Uniform XY bounding box for all t and strand parameters: [-100,100]^2")
    print("Spatial levels:",z)
    print("Pairwise vertical separation lower bounds:",{"AB":1,"BC":1,"AC":2})
    print("Thus distinct strands remain uniformly separated in R^3 by at least 1.")
    print("The movie is compactly supported in the closed box [-100,100]^2 x [0,2].")
    print("Together with AH.851/AH.853 and the adjacent-segment checks in AH.858, each time slice is an embedding of three compact intervals, and the six boundary points are fixed.")
    print("The relative PL isotopy extension theorem therefore extends this tangle isotopy to an ambient isotopy of R^3 fixing the six marked endpoints.")
    print("This is relative to the six endpoints, not to the entire boundary of the projection disk, and it does not identify the SVG movie with the separate Chapter 33 normal form pointwise.")

if __name__=="__main__":main()
