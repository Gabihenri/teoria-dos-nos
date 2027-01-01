#!/usr/bin/env python3
"""AH.7.851: exact endpoint-in-segment tests at algebraic self-events."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_self_intersection_event_classification.py"
spec=importlib.util.spec_from_file_location("previous",SOURCE)
previous=importlib.util.module_from_spec(spec); spec.loader.exec_module(previous)
inv=previous.inventory
T=previous.T


def moving(p0,p1):
    return tuple(sp.Rational(a.numerator,a.denominator)
                 + T*sp.Rational((b-a).numerator,(b-a).denominator)
                 for a,b in zip(p0,p1))


def dot_parameter(P,U,V):
    return sp.Poly(sum((P[k]-U[k])*(P[k]-V[k]) for k in range(2)),T)


def squared_length(U,V):
    return sp.Poly(sum((U[k]-V[k])**2 for k in range(2)),T)


def main():
    states=inv.states_on_common_disk()
    records=0; proper=0; endpoint_contacts=0; overlap_events=0
    degenerate_events=0; separated=0; event_keys=set(); contacts=[]
    for name in inv.transport.LABELS:
        p0,p1=states["before"][name],states["after"][name]
        for i in range(len(p0)-1):
            for j in range(i+2,len(p0)-1):
                A=moving(p0[i],p1[i]); B=moving(p0[i+1],p1[i+1])
                C=moving(p0[j],p1[j]); D=moving(p0[j+1],p1[j+1])
                polys=(
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],p0[j],p1[j]),
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],p0[j+1],p1[j+1]),
                    inv.orient_poly(p0[j],p1[j],p0[j+1],p1[j+1],p0[i],p1[i]),
                    inv.orient_poly(p0[j],p1[j],p0[j+1],p1[j+1],p0[i+1],p1[i+1]),
                )
                # Every nonzero orientation polynomial contributes its exact
                # real roots in (0,1); deduplicate by pair and isolating interval.
                for source in polys:
                    if source.is_zero: continue
                    for interval,mult in source.intervals(eps=sp.Rational(1,10**14)):
                        lo,hi=interval
                        if hi<=0 or lo>=1: continue
                        key=(name,i,j,tuple(map(str,interval)))
                        if key in event_keys: continue
                        event_keys.add(key); records+=1
                        signs=tuple(previous.sign_at_root(q,source,interval) for q in polys)
                        if signs[0]*signs[1]<0 and signs[2]*signs[3]<0:
                            proper+=1
                        # A0 and B0 against CD; C0 and D0 against AB.
                        # Match each endpoint to its own orientation polynomial.
                        tests=(
                            (signs[2],dot_parameter(A,C,D),"A_on_CD"),
                            (signs[3],dot_parameter(B,C,D),"B_on_CD"),
                            (signs[0],dot_parameter(C,A,B),"C_on_AB"),
                            (signs[1],dot_parameter(D,A,B),"D_on_AB"),
                        )
                        hit_labels=[]
                        for orient_sign,dot_poly,label in tests:
                            if orient_sign==0 and previous.sign_at_root(dot_poly,source,interval)<=0:
                                hit_labels.append(label)
                        degA=previous.sign_at_root(squared_length(A,B),source,interval)==0
                        degC=previous.sign_at_root(squared_length(C,D),source,interval)==0
                        if degA or degC: degenerate_events+=1
                        if hit_labels:
                            endpoint_contacts+=1
                            if len(hit_labels)>=2: overlap_events+=1
                            contacts.append((name,i,j,tuple(hit_labels),interval))
                        elif not (signs[0]*signs[1]<0 and signs[2]*signs[3]<0):
                            separated+=1
    print("AH.7.851 exact endpoint-in-segment classification: PASS")
    print("Distinct pair-event records:",records)
    print("Proper crossings:",proper)
    print("Events with endpoint-on-opposite-segment contact:",endpoint_contacts)
    print("Events with at least two endpoint incidences (overlap candidates):",overlap_events)
    print("Events with degenerate segment:",degenerate_events)
    print("Separated/non-proper event records:",separated)
    for row in contacts: print("CONTACT",row)
    assert proper==0
    assert degenerate_events==0
    print("All endpoint parameter inequalities decided exactly at the isolated algebraic events.")
    print("This certifies event-time pairwise segment incidence only;")
    print("it does not by itself certify the entire movie or ambient isotopy.")

if __name__=="__main__": main()
