#!/usr/bin/env python3
"""AH.7.883: compose the SVG endpoint bridge with the fixed-endpoint normal-form RIII isotopy."""
from pathlib import Path
import importlib.util
import runpy
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
BRIDGE=ROOT/"verificadores"/"tn_v_008_normal_form_endpoint_bridge.py"
NORMAL=ROOT/"verificadores"/"tn_v_008_endpoint_fixed_normal_form.py"
spec=importlib.util.spec_from_file_location("bridge",BRIDGE)
bridge=importlib.util.module_from_spec(spec);spec.loader.exec_module(bridge)

def main():
    print("PREREQUISITE AH.882 — SVG-to-normal-form endpoint bridge")
    runpy.run_path(str(BRIDGE),run_name="__main__")
    print("PREREQUISITE AH.867 — fixed-endpoint corrected normal form")
    runpy.run_path(str(NORMAL),run_name="__main__")
    x,y,z,t=sp.symbols("x y z t",real=True)
    phi=1-4*x**2
    psi=(z-1)*(z-2)/2
    shift=t*phi*psi
    jac=sp.Matrix([x,y+shift,z]).jacobian((x,y,z))
    assert sp.factor(jac.det())==1
    inverse_y=sp.expand(y-shift)
    assert sp.simplify((inverse_y+shift)-y)==0
    assert sp.simplify((y+shift)-shift-y)==0
    heights={"A":sp.Integer(2),"B":sp.Integer(1),"C":sp.Integer(0)}
    assert psi.subs(z,2)==0 and psi.subs(z,1)==0 and psi.subs(z,0)==1
    for name,h in heights.items():
        for xx in (-sp.Rational(1,2),sp.Rational(1,2)):
            yy={"A":0,"B":xx,"C":-xx}[name]
            assert sp.simplify(phi.subs(x,xx)*psi.subs(z,h))==0
            assert sp.simplify(yy+shift.subs({x:xx,z:h,t:sp.Rational(1,4)})-yy)==0
            assert sp.simplify(yy+shift.subs({x:xx,z:h,t:-sp.Rational(1,4)})-yy)==0
    print("Shifted normal-form shear: Jacobian determinant 1; inverse explicit.")
    print("Six marked endpoints fixed for all t; levels A=2, B=1, C=0.")
    for tv in (sp.Rational(-1,4),sp.Rational(1,4)):
        a,b=bridge.target_paths("before" if tv>0 else "after")["C"][2 if tv>0 else 1],None
        # Recover the two exact interior crossing abscissas from the target model.
        paths=bridge.target_paths("before" if tv>0 else "after")
        ac=next(p[0] for p in paths["A"][1:-1] if p[0]!=0)
        bc=next(p[0] for p in paths["B"][1:-1] if p[0]!=0)
        curve=lambda xx: -xx+tv*(1-4*xx**2)
        assert sp.simplify(curve(ac))==0
        assert sp.simplify(curve(bc)-bc)==0
        assert sp.simplify(curve(-sp.Rational(1,2))-sp.Rational(1,2))==0
        assert sp.simplify(curve(sp.Rational(1,2))+sp.Rational(1,2))==0
        derivative=sp.diff(curve(x),x)
        assert sp.simplify(derivative.subs(x,-sp.Rational(1,2)))<=0
        assert sp.simplify(derivative.subs(x,sp.Rational(1,2)))<=0
        assert sp.simplify(derivative.subs(x,0))<0
        print("t=",tv,"corrected C-arc crossing landmarks:","AC",ac,"BC",bc)
    print("The PL C-arc and corrected analytic C-arc are proper simple arcs")
    print("in the same rectangle with identical endpoints; A and B coincide.")
    print("The disk arc-isotopy theorem therefore connects each PL endpoint")
    print("representative to the corrected analytic normal-form endpoint")
    print("diagram, relative to the six boundary points.")
    print("Composing: SVG Before -> PL normal form at t=+1/4 -> corrected")
    print("normal form at t=+1/4 -> corrected normal-form isotopy -> corrected")
    print("normal form at t=-1/4 -> PL normal form at t=-1/4 -> SVG After.")
    print("All endpoint identifications are relative to the six marked points;")
    print("the per-strand disk isotopies are extended in disjoint height slabs.")
    print("AH.7.883 composite normal-form isotopy: PASS")
    print("This is an ambient-isotopy factorization, not a pointwise conjugacy")
    print("and not a single planar homeomorphism of the three projected arcs.")

if __name__=="__main__":main()
