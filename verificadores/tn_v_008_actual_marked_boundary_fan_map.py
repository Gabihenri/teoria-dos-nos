#!/usr/bin/env python3
"""AH.7.873: fan PL map using the actual six SVG endpoints."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
def load_boundary():
    spec=importlib.util.spec_from_file_location(
        "boundary831",ROOT/"verificadores"/"tn_v_008_marked_boundary_pl_map.py")
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    root=ET.parse(m.SVG).getroot()
    panels={}
    for panel in ("before","after"):
        endpoints,_=m.check_endpoint_cyclic_order(root,panel)
        panels[panel]={
          "R_B":endpoints["B"][1],
          "R_A":endpoints["A"][1],
          "R_C":endpoints["C"][1],
          "L_B":endpoints["B"][0],
          "L_A":endpoints["A"][0],
          "L_C":endpoints["C"][0],
        }
    return panels

ORDER=("R_B","R_A","R_C","L_B","L_A","L_C")
TARGET={
 "R_B":(F(1,2),F(1,2)),
 "R_A":(F(1,2),F(0)),
 "R_C":(F(1,2),F(-1,2)),
 "L_B":(F(-1,2),F(-1,2)),
 "L_A":(F(-1,2),F(0)),
 "L_C":(F(-1,2),F(1,2)),
}

def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def turn(a,b,c): return det(sub(b,a),sub(c,b))
def center(poly):
    n=F(len(poly))
    return (sum(p[0] for p in poly)/n,sum(p[1] for p in poly)/n)

def audit_polygon(poly,name):
    turns=[turn(poly[i],poly[(i+1)%6],poly[(i+2)%6]) for i in range(6)]
    assert all(v<=0 for v in turns) and any(v<0 for v in turns),(name,"not clockwise weakly convex",turns)
    o=center(poly)
    fan=[det(sub(poly[i],o),sub(poly[(i+1)%6],o)) for i in range(6)]
    assert all(v<0 for v in fan),(name,"fan not consistently oriented",fan)
    return o,turns,fan

def main():
    panels=load_boundary()
    for panel,marks in panels.items():
        source=[marks[k] for k in ORDER]
        target=[TARGET[k] for k in ORDER]
        so,st,sf=audit_polygon(source,panel+" actual SVG boundary")
        to,tt,tf=audit_polygon(target,panel+" normalized target boundary")
        ratios=[tf[i]/sf[i] for i in range(6)]
        assert all(r>0 for r in ratios)
        # Each affine fan triangle maps source center and adjacent
        # marked vertices to the corresponding target triangle.
        print(panel,"boundary labels:",ORDER)
        print(panel,"source fan center:",so)
        print(panel,"target fan center:",to)
        print(panel,"source fan determinants:",sf)
        print(panel,"target fan determinants:",tf)
        print(panel,"positive affine orientation ratios:",ratios)
        print(panel,"all six actual SVG endpoints mapped label-preservingly")
    print("AH.7.873 actual marked-boundary fan PL map: PASS")
    print("The source polygons are the actual six endpoint coordinates")
    print("parsed from the SVG, not the abstract polygons of AH.831.")
    print("The target is the normalized six-point boundary of the normal form.")
    print("A fan map gives a PL homeomorphism of the two marked disks.")
    print("This is a boundary/disk map only; it does not yet prove that")
    print("the three strandwise PL maps extend to a common 3D homeomorphism.")

if __name__=="__main__":
    main()
