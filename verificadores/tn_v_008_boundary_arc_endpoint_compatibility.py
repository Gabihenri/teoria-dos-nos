#!/usr/bin/env python3
"""AH.7.874: common-disk boundary fan compatible with strandwise arc endpoints."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

boundary=load("ah873","verificadores/tn_v_008_actual_marked_boundary_fan_map.py")
strand=load("ah871","verificadores/tn_v_008_strandwise_pl_landmark_map.py")
comb=load("ah859","verificadores/tn_v_008_ch33_combinatorial_correspondence.py")
ORDER=("R_B","R_A","R_C","L_B","L_A","L_C")
TARGET=boundary.TARGET
PAIR={"A":("L_A","R_A"),"B":("L_B","R_B"),"C":("L_C","R_C")}

def det(a,b): return sp.simplify(a[0]*b[1]-a[1]*b[0])
def sub(a,b): return (sp.simplify(a[0]-b[0]),sp.simplify(a[1]-b[1]))
def xy(p): return (sp.Rational(p[0]),sp.Rational(p[1]))
def center(poly):
    n=sp.Integer(len(poly))
    return (sp.simplify(sum(p[0] for p in poly)/n),
            sp.simplify(sum(p[1] for p in poly)/n))

def audit(poly,label):
    turns=[det(sub(poly[(i+1)%6],poly[i]),sub(poly[(i+2)%6],poly[(i+1)%6])) for i in range(6)]
    assert all(v<=0 for v in turns) and any(v<0 for v in turns),(label,"not clockwise weakly convex",turns)
    o=center(poly)
    fan=[det(sub(poly[i],o),sub(poly[(i+1)%6],o)) for i in range(6)]
    assert all(v<0 for v in fan),(label,"degenerate or reversed fan triangle",fan)
    return o,turns,fan

def main():
    states=comb.inv.states_on_common_disk()
    for panel,t in (("before",sp.Rational(1,4)),("after",sp.Rational(-1,4))):
        paths=states[panel]
        source_marks={
          "R_B":xy(paths["B"][-1]),"R_A":xy(paths["A"][-1]),"R_C":xy(paths["C"][-1]),
          "L_B":xy(paths["B"][0]),"L_A":xy(paths["A"][0]),"L_C":xy(paths["C"][0]),
        }
        source=[source_marks[k] for k in ORDER]
        target=[tuple(sp.Rational(v) for v in TARGET[k]) for k in ORDER]
        so,st,sf=audit(source,panel+" common-disk source")
        to,tt,tf=audit(target,panel+" normal-form target")
        ratios=[sp.simplify(tf[i]/sf[i]) for i in range(6)]
        assert all(r>0 for r in ratios)
        target_paths=strand.target_polyline(t)
        for name in "ABC":
            left,right=PAIR[name]
            assert xy(paths[name][0])==source_marks[left]
            assert xy(paths[name][-1])==source_marks[right]
            assert xy(target_paths[name][0])==tuple(sp.Rational(v) for v in TARGET[left])
            assert xy(target_paths[name][-1])==tuple(sp.Rational(v) for v in TARGET[right])
            print(panel,name,left,"->",right,"exact source/target endpoint pairing: PASS")
        print(panel,"common-disk fan center:",so)
        print(panel,"fan determinants:",sf)
        print(panel,"positive affine determinant ratios:",ratios)
    print("AH.7.874 common-disk boundary/arc endpoint compatibility: PASS")
    print("The disk fan is now built in the same common-disk coordinate chart")
    print("used by AH.871, rather than directly in raw SVG coordinates.")
    print("Its restriction to all six marked points agrees exactly with the")
    print("endpoint pairing of the three strandwise PL arc maps.")
    print("This establishes endpoint compatibility only, not interior trace")
    print("compatibility or a common ambient 3D extension.")

if __name__=="__main__":
    main()
