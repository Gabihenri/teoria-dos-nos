#!/usr/bin/env python3
"""AH.7.874: exact compatibility of the marked-disk map with all six arc endpoints."""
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

def xy(p):
    return tuple(sp.simplify(v) for v in p[:2])

def main():
    source_marks=boundary.load_boundary()
    states=comb.inv.states_on_common_disk()
    expected={
      "A":("L_A","R_A"),
      "B":("L_B","R_B"),
      "C":("L_C","R_C"),
    }
    for panel,t in (("before",sp.Rational(1,4)),("after",sp.Rational(-1,4))):
        target=strand.target_polyline(t)
        marks=source_marks[panel]
        print(panel,"boundary-to-arc endpoint compatibility")
        for name in "ABC":
            source=states[panel][name]
            source_left=xy(source[0]); source_right=xy(source[-1])
            target_left=xy(target[name][0]); target_right=xy(target[name][-1])
            left_label,right_label=expected[name]
            assert source_left==tuple(sp.Rational(v) for v in marks[left_label]),(
                panel,name,"source left endpoint mismatch",source_left,marks[left_label])
            assert source_right==tuple(sp.Rational(v) for v in marks[right_label]),(
                panel,name,"source right endpoint mismatch",source_right,marks[right_label])
            assert target_left==tuple(sp.Rational(v) for v in boundary.TARGET[left_label]),(
                panel,name,"target left endpoint mismatch",target_left,boundary.TARGET[left_label])
            assert target_right==tuple(sp.Rational(v) for v in boundary.TARGET[right_label]),(
                panel,name,"target right endpoint mismatch",target_right,boundary.TARGET[right_label])
            print(name,left_label,"->",right_label,": exact endpoint match")
        print(panel,"all six boundary restrictions agree with the three arc maps")
    print("AH.7.874 boundary/arc endpoint compatibility: PASS")
    print("The AH.873 disk homeomorphism restricts at each marked boundary")
    print("point to the same endpoint pairing used by the AH.871 strandwise")
    print("PL arc maps, in both Before and After panels.")
    print("This is exact compatibility on the six endpoints only.")
    print("It does not establish that the disk map carries the complete")
    print("interior strand traces to the target traces, nor a common 3D")
    print("ambient extension of the three arc maps.")

if __name__=="__main__":
    main()
