#!/usr/bin/env python3
"""AH.7.854 diagnostic: exact global algebraic-time ledger for inter-strand events.\n\nRevision 2027-01-02: separate boundary-time contacts from interior algebraic events.

This is diagnostic only. It does not relax or replace the AH.854 assertions.
"""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_interstrand_crossing_audit.py"
spec=importlib.util.spec_from_file_location("audit",SOURCE)
audit=importlib.util.module_from_spec(spec); spec.loader.exec_module(audit)
inc=audit.inc
inv=audit.inv
T=audit.T

PAIRS=(("A","B"),("A","C"),("B","C"))


def event_records():
    states=inv.states_on_common_disk()
    def direct_orient(P,Q,R):
        return sp.cancel((Q[0]-P[0])*(R[1]-P[1])-(Q[1]-P[1])*(R[0]-P[0]))
    def direct_sign(v):
        return 1 if v>0 else -1 if v<0 else 0
    records=[]
    boundary_contacts=0
    for left,right in PAIRS:
        pair=(left,right)
        p0,p1=states["before"][left],states["after"][left]
        q0,q1=states["before"][right],states["after"][right]
        for i in range(len(p0)-1):
            for j in range(len(q0)-1):
                A=inc.moving(p0[i],p1[i]); B=inc.moving(p0[i+1],p1[i+1])
                C=inc.moving(q0[j],q1[j]); D=inc.moving(q0[j+1],q1[j+1])
                boundary_polys=(
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j]),
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j+1],q1[j+1]),
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i],p1[i]),
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i+1],p1[i+1]),
                )
                for t in (sp.Rational(0),sp.Rational(1)):
                    vals=tuple(tuple(v.subs(T,t) for v in P) for P in (A,B,C,D))
                    boundary_signs=tuple(audit.sign(z,t) for z in boundary_polys)
                    direct_signs=tuple(direct_sign(v) for v in (
                        direct_orient(vals[0],vals[1],vals[2]),
                        direct_orient(vals[0],vals[1],vals[3]),
                        direct_orient(vals[2],vals[3],vals[0]),
                        direct_orient(vals[2],vals[3],vals[1]),
                    ))
                    if audit.closed_segment_hit(*vals) and not audit.strict_cross(boundary_signs):
                        boundary_contacts+=1
                        tests=((boundary_signs[2],A,C,D,"A_on_CD"),
                               (boundary_signs[3],B,C,D,"B_on_CD"),
                               (boundary_signs[0],C,A,B,"C_on_AB"),
                               (boundary_signs[1],D,A,B,"D_on_AB"))
                        hits=[]
                        raw=[]
                        for orient,P,U,V,label in tests:
                            if orient==0:
                                point=tuple(sp.cancel(v.subs(T,t)) for v in P)
                                products=tuple(sp.cancel((point[k]-U[k].subs(T,t))*(point[k]-V[k].subs(T,t))) for k in range(2))
                                inside=all(v<=0 for v in products)
                                raw.append((label,point,products,inside))
                                if inside: hits.append((label,point))
                        lengths=(sp.cancel(sum((A[k].subs(T,t)-B[k].subs(T,t))**2 for k in range(2))),
                                 sp.cancel(sum((C[k].subs(T,t)-D[k].subs(T,t))**2 for k in range(2))))
                        print("BOUNDARY_CONTACT",pair,"t=",t,"segments=",(i,j),
                              "orientation_signs=",boundary_signs,"direct_orientation_signs=",direct_signs,"incidences=",tuple(hits),
                              "collinear_tests=",tuple(raw),"squared_lengths=",lengths)
                polys=(
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j]),
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j+1],q1[j+1]),
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i],p1[i]),
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i+1],p1[i+1]),
                )
                groups,_=audit.root_groups(polys)
                for k,(lo,hi,group) in enumerate(groups):
                    source=group[0][0]; interval=(lo,hi)
                    signs=tuple(audit.prev.sign_at_root(z,source,interval) for z in polys)
                    tests=(
                        ("A_on_CD",signs[2],A,C,D),
                        ("B_on_CD",signs[3],B,C,D),
                        ("C_on_AB",signs[0],C,A,B),
                        ("D_on_AB",signs[1],D,A,B),
                    )
                    contacts=[]
                    contact_points=[]
                    collinear_tests=[]
                    for label,orientation,P,U,V in tests:
                        if orientation==0:
                            products=audit.coordinate_products(P,U,V)
                            coordinate_signs=tuple(audit.prev.sign_at_root(z,source,interval) for z in products)
                            inside=all(z<=0 for z in coordinate_signs)
                            collinear_tests.append((label,inside,coordinate_signs,P,U,V))
                            if inside:
                                contacts.append(label)
                                contact_points.append((label,P,U,V))
                    def cross(t):
                        vals=tuple(audit.sign(z,t) for z in polys)
                        return audit.strict_cross(vals)
                    left_bound=groups[k-1][1] if k else sp.Rational(0)
                    right_bound=groups[k+1][0] if k+1<len(groups) else sp.Rational(1)
                    before=(left_bound+lo)/2
                    after=(hi+right_bound)/2
                    records.append({
                        "pair":(left,right),"segments":(i,j),
                        "lo":lo,"hi":hi,"polys":polys,"source":source,
                        "contacts":tuple(contacts),"contact_points":tuple(contact_points),
                        "collinear_tests":tuple(collinear_tests),
                        "before":cross(before),"after":cross(after),"signs":signs,
                    })
    return records,boundary_contacts


def same_root(a,b):
    lo=max(a["lo"],b["lo"]); hi=min(a["hi"],b["hi"])
    if lo>hi: return False
    return any(audit.shared_root(p,q,lo,hi)
               for p in a["polys"] for q in b["polys"])


def global_groups(records):
    groups=[]
    for rec in records:
        matches=[g for g in groups if any(same_root(rec,x) for x in g)]
        if not matches:
            groups.append([rec]); continue
        base=matches[0]; base.append(rec)
        for other in matches[1:]:
            base.extend(other); groups.remove(other)
    groups.sort(key=lambda g:max(x["lo"] for x in g))
    return groups


def main():
    records,boundary_contacts=event_records()
    groups=global_groups(records)
    print("AH.7.854 GLOBAL ALGEBRAIC EVENT LEDGER — DIAGNOSTIC ONLY")
    print("Segment-pair event records:",len(records))
    print("Distinct global algebraic event times:",len(groups))
    total_contacts=0; total_transitions=0
    for k,g in enumerate(groups,1):
        lo=max(x["lo"] for x in g); hi=min(x["hi"] for x in g)
        if lo>hi:
            raise AssertionError("global root cluster has empty isolator intersection")
        contacts=[x for x in g if x["contacts"]]
        transitions=[x for x in g if x["before"]!=x["after"]]
        total_contacts+=sum(len(x["contacts"]) for x in contacts)
        total_transitions+=len(transitions)
        print("GLOBAL_ROOT",k,"isolator=",(str(lo),str(hi)),
              "records=",len(g),"contact_records=",len(contacts),
              "contact_incidences=",sum(len(x["contacts"]) for x in contacts),
              "transition_records=",len(transitions))
        # Deduplicate endpoint incidences by exact algebraic point coordinates
        # within this global root. Keep every segment/endpoint incidence as provenance.
        point_classes=[]
        for x in g:
            for label,P,U,V in x["contact_points"]:
                placed=False
                for cls in point_classes:
                    Q=cls[0]["point"]
                    if all(audit.prev.sign_at_root(
                        sp.Poly(sp.expand(P[d]-Q[d]),T),g[0]["source"],(lo,hi)
                    )==0 for d in range(2)):
                        cls.append({"point":P,"pair":x["pair"],"segments":x["segments"],
                                    "endpoint":label,"segment_data":(U,V)})
                        placed=True
                        break
                if not placed:
                    point_classes.append([{"point":P,"pair":x["pair"],"segments":x["segments"],
                                           "endpoint":label,"segment_data":(U,V)}])
        print("  UNIQUE_GEOMETRIC_CONTACT_POINTS",len(point_classes))
        for point_id,cls in enumerate(point_classes,1):
            provenance=tuple((z["pair"],z["segments"],z["endpoint"]) for z in cls)
            print("  CONTACT_POINT_CLASS",point_id,
                  "coordinates=",tuple(str(v) for v in cls[0]["point"]),
                  "incidences=",provenance)
        for x in g:
            if x["contacts"] or x["before"]!=x["after"]:
                print("  LOCAL",x["pair"],"segments=",x["segments"],
                      "before=",x["before"],"after=",x["after"],
                      "contacts=",x["contacts"],"signs=",x["signs"])
                if x["before"]!=x["after"]:
                    for label,inside,coordinate_signs,P,U,V in x["collinear_tests"]:
                        print("  TRANSITION_ENDPOINT_TEST",label,"finite_segment=",inside,
                              "coordinate_signs=",coordinate_signs,
                              "point=",tuple(str(v) for v in P))
    print("Interior algebraic-root endpoint incidences:",total_contacts)
    print("Boundary-time endpoint contacts (t=0,1):",boundary_contacts)
    print("Total endpoint contacts under original counting:",total_contacts+boundary_contacts)
    print("TOTAL segment-pair status changes:",total_transitions)
    print("NOTE: incidence and transition totals are different observables.")
    print("NOTE: geometric contact classes above are deduplicated by exact algebraic")
    print("      equality of both coordinates at the same global event root.")
    print("NOTE: each provenance tuple preserves strand pair, segment indices,")
    print("      and which endpoint of the segment pair is incident.")
    print("NOTE: this ledger does not certify AH.854 or change its acceptance tests.")


if __name__=="__main__":
    main()
