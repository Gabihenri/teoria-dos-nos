#!/usr/bin/env python3
"""AH.7.875: exact boundary chart transition from raw SVG to common disk."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

raw=load("ah873","verificadores/tn_v_008_actual_marked_boundary_fan_map.py")
comb=load("ah859","verificadores/tn_v_008_ch33_combinatorial_correspondence.py")
ORDER=("R_B","R_A","R_C","L_B","L_A","L_C")

def sub(a,b): return (sp.simplify(a[0]-b[0]),sp.simplify(a[1]-b[1]))
def det(a,b): return sp.simplify(a[0]*b[1]-a[1]*b[0])
def center(poly):
    n=sp.Integer(len(poly))
    return (sp.simplify(sum(p[0] for p in poly)/n),sp.simplify(sum(p[1] for p in poly)/n))
def audit(poly,label):
    turns=[det(sub(poly[(i+1)%6],poly[i]),sub(poly[(i+2)%6],poly[(i+1)%6])) for i in range(6)]
    assert all(v<=0 for v in turns) and any(v<0 for v in turns),(label,"not clockwise weakly convex",turns)
    o=center(poly)
    fan=[det(sub(poly[i],o),sub(poly[(i+1)%6],o)) for i in range(6)]
    assert all(v<0 for v in fan),(label,"degenerate/reversed fan triangle",fan)
    return o,turns,fan

def main():
    raw_panels=raw.load_boundary()
    states=comb.inv.states_on_common_disk()
    for panel in ("before","after"):
        paths=states[panel]
        common={
          "R_B":tuple(sp.Rational(v) for v in paths["B"][-1]),
          "R_A":tuple(sp.Rational(v) for v in paths["A"][-1]),
          "R_C":tuple(sp.Rational(v) for v in paths["C"][-1]),
          "L_B":tuple(sp.Rational(v) for v in paths["B"][0]),
          "L_A":tuple(sp.Rational(v) for v in paths["A"][0]),
          "L_C":tuple(sp.Rational(v) for v in paths["C"][0]),
        }
        source=[tuple(sp.Rational(v) for v in raw_panels[panel][k]) for k in ORDER]
        target=[common[k] for k in ORDER]
        so,st,sf=audit(source,panel+" raw SVG boundary")
        to,tt,tf=audit(target,panel+" common-disk boundary")
        ratios=[sp.simplify(tf[i]/sf[i]) for i in range(6)]
        assert all(r>0 for r in ratios)
        for label in ORDER:
            assert tuple(sp.Rational(v) for v in raw_panels[panel][label])==source[ORDER.index(label)]
            assert common[label]==target[ORDER.index(label)]
        print(panel,"raw SVG fan center:",so)
        print(panel,"common-disk fan center:",to)
        print(panel,"raw SVG fan determinants:",sf)
        print(panel,"common-disk fan determinants:",tf)
        print(panel,"positive chart-transition determinant ratios:",ratios)
        print(panel,"six marked labels preserved:",ORDER)
    print("AH.7.875 raw-SVG to common-disk boundary chart transition: PASS")
    print("An orientation-preserving PL disk homeomorphism is defined by")
    print("the corresponding six marked boundary vertices and fan centers.")
    print("This supplies the missing boundary chart transition between")
    print("the AH.873 raw-SVG disk and the AH.874 common-disk chart.")
    print("It does not yet show that the full strand traces are carried")
    print("compatibly, or that a 3D ambient extension exists.")

if __name__=="__main__":
    main()
