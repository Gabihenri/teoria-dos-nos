#!/usr/bin/env python3
"""AH.7.884: explicit graph-linear PL isotopy from endpoint PL C-arcs to the corrected analytic normal form."""
from pathlib import Path
import importlib.util
import runpy
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
BRIDGE=ROOT/"verificadores"/"tn_v_008_normal_form_endpoint_bridge.py"
spec=importlib.util.spec_from_file_location("bridge",BRIDGE)
bridge=importlib.util.module_from_spec(spec);spec.loader.exec_module(bridge)

x,s=sp.symbols("x s",real=True)

def sign_exact(v):
    v=sp.simplify(v)
    if v==0:return 0
    if v.is_positive:return 1
    if v.is_negative:return -1
    raise AssertionError(("sign undecided",v))

def graph_y(path,x0):
    for p,q in zip(path,path[1:]):
        if p[0]<=x0<=q[0]:
            u=sp.simplify((x0-p[0])/(q[0]-p[0]))
            return sp.simplify(p[1]+u*(q[1]-p[1]))
    raise AssertionError(("x outside graph",x0,path))

def main():
    print("PREREQUISITE AH.882 — endpoint PL bridge")
    runpy.run_path(str(BRIDGE),run_name="__main__")
    for panel,tv in (("before",sp.Rational(1,4)),("after",-sp.Rational(1,4))):
        paths=bridge.target_paths(panel)
        c=paths["C"]
        assert all(c[i][0]<c[i+1][0] for i in range(len(c)-1))
        analytic=tuple((p[0],sp.simplify(-p[0]+tv*(1-4*p[0]**2))) for p in c)
        # The PL graph and analytic graph agree at endpoints and both marked crossings.
        assert c[0]==analytic[0] and c[-1]==analytic[-1]
        a_cross=next(p for p in c if p[1]==0)
        b_cross=next(p for p in c if p[1]==p[0])
        assert c[c.index(a_cross)]==analytic[c.index(a_cross)]
        assert c[c.index(b_cross)]==analytic[c.index(b_cross)]
        assert a_cross[0]!=b_cross[0] and a_cross[0]!=0 and b_cross[0]!=0
        print(panel,"fixed AC landmark:",a_cross,"fixed BC landmark:",b_cross)
        # Each intermediate arc is the graph of the convex interpolation of
        # the two ordinate lists over the same strictly increasing x-knots.
        intermediate=tuple((p[0],sp.simplify((1-s)*p[1]+s*q[1])) for p,q in zip(c,analytic))
        assert all(intermediate[i][0]<intermediate[i+1][0] for i in range(len(intermediate)-1))
        # Both differences f(x)-0 and f(x)-x are strictly decreasing;
        # their PL interpolants are strictly decreasing on every knot interval.
        f=sp.expand(-x+tv*(1-4*x**2))
        dA=sp.diff(f,x);dB=sp.diff(f-x,x)
        assert sign_exact(dA.subs(x,-sp.Rational(1,2)))<=0 and sign_exact(dA.subs(x,sp.Rational(1,2)))<=0
        assert sign_exact(dA.subs(x,0))==-1
        assert all(sign_exact(dB.subs(x,q))==-1 for q in (-sp.Rational(1,2),0,sp.Rational(1,2)))
        # For A and B, strict monotonicity plus opposite endpoint signs
        # gives exactly one zero, fixed at the corresponding marked vertex.
        for label,baseline,landmark in (("AC",sp.Integer(0),a_cross),("BC",x,b_cross)):
            vals=[];pl_values=[];analytic_values=[]
            for (xx,yy),(xa,ya) in zip(c,analytic):
                assert xx==xa
                d0=sp.simplify(yy-(baseline.subs(x,xx) if baseline==x else baseline))
                d1=sp.simplify(ya-(baseline.subs(x,xx) if baseline==x else baseline))
                assert sign_exact(d0)==sign_exact(d1),(panel,label,xx,d0,d1)
                vals.append(sign_exact(d0));pl_values.append(d0);analytic_values.append(d1)
            zeros=[i for i,v in enumerate(vals) if v==0]
            assert len(zeros)==1 and c[zeros[0]]==landmark,(panel,label,vals,zeros,landmark)
            assert all(pl_values[i]>pl_values[i+1] for i in range(len(pl_values)-1)),(panel,label,pl_values)
            assert all(analytic_values[i]>analytic_values[i+1] for i in range(len(analytic_values)-1)),(panel,label,analytic_values)
            assert all(vals[i]*vals[i+1]>=0 for i in range(len(vals)-1))
            assert all(not (vals[i]==0 and vals[i+1]==0) for i in range(len(vals)-1))
            print(panel,label,"strictly decreasing PL/analytic differences; unique crossing for every s at x=",landmark[0])
        # A and B are fixed; their unique intersection remains the origin.
        ab_hits=set()
        for p,q in zip(paths["A"],paths["A"][1:]):
            for r,u in zip(paths["B"],paths["B"][1:]):
                h=bridge.segment_cross(p,q,r,u)
                if h is not None:ab_hits.add(tuple(map(sp.simplify,h)))
        assert ab_hits=={(sp.Integer(0),sp.Integer(0))},(panel,ab_hits)
        # At x=0 the PL and analytic C graphs have the same strict sign,
        # so their convex interpolation never meets AB at the origin.
        y_pl=graph_y(c,sp.Integer(0))
        y_an=sp.simplify(tv)
        assert sign_exact(y_pl)==sign_exact(y_an)!=0,(panel,y_pl,y_an)
        print(panel,"AB remains uniquely at (0,0); C_s(0) stays strictly on one side:",y_pl,y_an)
        print(panel,"explicit graph isotopy: endpoints and AC/BC landmarks fixed; no extra pairwise crossings.")
    print("AH.7.884 explicit graph-arc isotopy: PASS")
    print("For each panel, C_s(x)=(1-s) C_PL(x)+s C_analytic(x) on the common x-knot partition.")
    print("Every slice is a proper graph (piecewise linear plus quadratic) with fixed endpoints and fixed AC/BC crossing landmarks.")
    print("This explicitly replaces the arc-isotopy existence step between AH.871 and AH.867.")
    print("The separate SVG-to-PL arc isotopy in AH.882 still uses the PL arc-isotopy theorem; it is not claimed explicit here.")

if __name__=="__main__":main()
