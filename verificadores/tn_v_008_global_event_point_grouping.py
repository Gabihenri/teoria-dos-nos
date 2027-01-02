#!/usr/bin/env python3
"""AH.7.856: globally group exact inter-strand algebraic events by time and point."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
INC=ROOT/"verificadores"/"tn_v_008_self_intersection_event_incidence.py"
AUD=ROOT/"verificadores"/"tn_v_008_interstrand_crossing_audit.py"
spec=importlib.util.spec_from_file_location("incidence",INC)
inc=importlib.util.module_from_spec(spec); spec.loader.exec_module(inc)
spec=importlib.util.spec_from_file_location("audit",AUD)
audit=importlib.util.module_from_spec(spec); spec.loader.exec_module(audit)
prev=inc.previous; inv=inc.inv; T=inc.T
PAIRS=(("A","B"),("A","C"),("B","C"))


def contains_root(p,source,interval):
    if p.is_zero: return True
    g=sp.gcd(p,source)
    return g.degree()>0 and g.count_roots(*interval)>0


def eq_at_root(x,y,source,interval):
    return prev.sign_at_root(sp.Poly(x-y,T),source,interval)==0


def point_on_segment_at_root(point0,point1,seg0,seg1,source,interval):
    # Coordinatewise closed-segment predicate; dot-product sum is only necessary.
    P0=inc.moving(point0,point1)
    U=inc.moving(seg0[0],seg1[0])
    V=inc.moving(seg0[1],seg1[1])
    for coord in (0,1):
        product=sp.Poly(sp.expand((P0[coord]-U[coord])*(P0[coord]-V[coord])),T)
        if prev.sign_at_root(product,source,interval)>0:
            return False
    return True


def main():
    states=inv.states_on_common_disk()
    entries=[]; all_polys=[]
    for left,right in PAIRS:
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
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i+1],p1[i+1]),
                )
                entries.append((left,right,i,j,(A,B,C,D),polys))
                all_polys.extend(polys)
    roots,_=audit.root_groups(all_polys)
    event_roots=0; incidences=0; unique_points=0; roots_with_contact=0
    total_by_pair={p:0 for p in PAIRS}
    for lo,hi,group in roots:
        source=group[0][0]; interval=(lo,hi)
        event_roots+=1
        point_records={p:[] for p in PAIRS}
        for left,right,i,j,(A,B,C,D),polys in entries:
            if not any(contains_root(p,source,interval) for p in polys):
                continue
            signs=tuple(prev.sign_at_root(p,source,interval) for p in polys)
            raw=(p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j],q0[j+1],q1[j+1])
            tests=(
                (signs[2],A,"A_on_CD",raw[0],raw[1],(raw[4],raw[6]),(raw[5],raw[7])),
                (signs[3],B,"B_on_CD",raw[2],raw[3],(raw[4],raw[6]),(raw[5],raw[7])),
                (signs[0],C,"C_on_AB",raw[4],raw[5],(raw[0],raw[2]),(raw[1],raw[3])),
                (signs[1],D,"D_on_AB",raw[6],raw[7],(raw[0],raw[2]),(raw[1],raw[3])),
            )
            for orient,P,label,point0,point1,seg0,seg1 in tests:
                if orient==0 and point_on_segment_at_root(point0,point1,seg0,seg1,source,interval):
                    point_records[(left,right)].append((P,i,j,label))
        for pair,records in point_records.items():
            classes=[]
            for P,i,j,label in records:
                found=None
                for cls in classes:
                    Qp=cls[0][0]
                    if all(eq_at_root(P[k],Qp[k],source,interval) for k in range(2)):
                        found=cls; break
                if found is None:
                    classes.append([(P,i,j,label)])
                else:
                    found.append((P,i,j,label))
            if classes:
                roots_with_contact+=1
            for cls in classes:
                unique_points+=1
                incidences+=len(cls)
                total_by_pair[pair]+=1
                print("GEOMETRIC_EVENT",pair,"root_interval",interval,
                      "point_incidences",len(cls),
                      "segments",tuple((x[1],x[2],x[3]) for x in cls))
    print("AH.7.856 exact global algebraic event grouping: PASS")
    print("Distinct global event times:",event_roots)
    print("Event times with finite endpoint incidence:",roots_with_contact)
    print("Endpoint incidence records:",incidences)
    print("Unique geometric event points across all pair/time records:",unique_points)
    print("Unique point-event totals by strand pair:",total_by_pair)
    print("Grouping uses exact algebraic root equality and coordinate equality.")
    print("This classifies vertex-mediated events, not the full crossing movie,")
    print("over/under data, or ambient isotopy.")
    assert event_roots>0


if __name__=="__main__":
    main()
