#!/usr/bin/env python3
"""AH.7.890: cross-check AH.856 and AH.841 finite-segment predicates at shared roots."""
from pathlib import Path
import importlib.util

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

group=load("group","verificadores/tn_v_008_global_event_point_grouping.py")
inc=group.inc
finite=load("finite_incidence","verificadores/tn_v_008_finite_segment_incidence.py")
audit=group.audit; prev=group.prev; inv=group.inv

def main():
    states=inv.states_on_common_disk()
    entries=[]
    for left,right in group.PAIRS:
        p0,p1=states["before"][left],states["after"][left]
        q0,q1=states["before"][right],states["after"][right]
        for i in range(len(p0)-1):
            for j in range(len(q0)-1):
                A=inc.moving(p0[i],p1[i]); B=inc.moving(p0[i+1],p1[i+1])
                C=inc.moving(q0[j],q1[j]); D=inc.moving(q0[j+1],q1[j+1])
                polys=(
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j]),
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j+1],q1[j+1]),
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i],p1[i]),
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i+1],p1[i+1]))
                raw=(p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j],q0[j+1],q1[j+1])
                entries.append((left,right,i,j,(A,B,C,D),polys,raw))
    roots,_=audit.root_groups([p for e in entries for p in e[5]])
    checked=0; dot_true=0; coordinate_true=0; mismatches=[]
    for lo,hi,root_group in roots:
        source=root_group[0][0]; interval=(lo,hi)
        for left,right,i,j,(A,B,C,D),polys,raw in entries:
            if not any(group.contains_root(p,source,interval) for p in polys):
                continue
            signs=tuple(prev.sign_at_root(p,source,interval) for p in polys)
            tests=((signs[2],A,C,D,"A_on_CD",raw[0],raw[1],(raw[4],raw[6]),(raw[5],raw[7])),
                   (signs[3],B,C,D,"B_on_CD",raw[2],raw[3],(raw[4],raw[6]),(raw[5],raw[7])),
                   (signs[0],C,A,B,"C_on_AB",raw[4],raw[5],(raw[0],raw[2]),(raw[1],raw[3])),
                   (signs[1],D,A,B,"D_on_AB",raw[6],raw[7],(raw[0],raw[2]),(raw[1],raw[3])))
            for orient,P,U,V,label,point0,point1,seg0,seg1 in tests:
                if orient!=0: continue
                dot_hit=prev.sign_at_root(audit.dot(P,U,V),source,interval)<=0
                coord_hit=finite.point_on_segment_at_root(point0,point1,seg0,seg1,source,interval)
                checked+=1
                dot_true+=int(dot_hit); coordinate_true+=int(coord_hit)
                print("PREDICATE_CHECK",left+right,i,j,interval,label,
                      "dot=",dot_hit,"coordinate=",coord_hit)
                if dot_hit!=coord_hit:
                    mismatches.append((left,right,i,j,interval,label,dot_hit,coord_hit))
    print("AH.7.890 exact predicate cross-check:",
          "PASS" if (checked==214 and dot_true==10 and coordinate_true==0 and len(mismatches)==10) else "UNEXPECTED")
    print("Collinear endpoint incidences checked:",checked)
    print("Dot-product predicate accepts:",dot_true)
    print("AH.841 coordinate predicate accepts:",coordinate_true)
    print("Predicate mismatches:",len(mismatches))
    for row in mismatches: print("MISMATCH",row)
    print("This compares predicates at shared algebraic roots only;")
    print("it does not reconcile root enumeration or certify AH.854.")
    assert checked==214 and dot_true==10 and coordinate_true==0 and len(mismatches)==10

if __name__=="__main__": main()
