#!/usr/bin/env python3
"""AH.7.887: classify exact orientation-event sign changes across algebraic times."""
from pathlib import Path
import importlib.util
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]
INC=ROOT/"verificadores"/"tn_v_008_self_intersection_event_incidence.py"
AUD=ROOT/"verificadores"/"tn_v_008_interstrand_crossing_audit.py"
spec=importlib.util.spec_from_file_location("incidence",INC); inc=importlib.util.module_from_spec(spec); spec.loader.exec_module(inc)
spec=importlib.util.spec_from_file_location("audit",AUD); audit=importlib.util.module_from_spec(spec); spec.loader.exec_module(audit)
T=inc.T; PAIRS=(("A","B"),("A","C"),("B","C"))

def sign_at(p,x):
    v=sp.sign(sp.cancel(p.subs(T,x)))
    assert v in (-1,0,1)
    return int(v)

def main():
    states=inc.inv.states_on_common_disk()
    records=[]; polys=[]
    for L,R in PAIRS:
        p0,p1=states["before"][L],states["after"][L]
        q0,q1=states["before"][R],states["after"][R]
        for i in range(len(p0)-1):
            for j in range(len(q0)-1):
                quartet=(
                  inc.inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j]),
                  inc.inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j+1],q1[j+1]),
                  inc.inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i],p1[i]),
                  inc.inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i+1],p1[i+1]),
                )
                records.append((L,R,i,j,quartet)); polys.extend(p for p in quartet if not p.is_zero)
    roots,_=audit.root_groups(polys)
    assert len(roots)==108, f"event-time partition changed: {len(roots)}"
    counts={"sign_change":0,"touch_no_sign_change":0,"boundary_root":0}
    by_pair={pair:{"sign_change":0,"touch_no_sign_change":0} for pair in PAIRS}
    detail=[]
    for k,(lo,hi,group) in enumerate(roots):
        left=sp.Rational(0) if k==0 else roots[k-1][1]
        right=sp.Rational(1) if k==len(roots)-1 else roots[k+1][0]
        xl=(left+lo)/2; xr=(hi+right)/2
        active=[]
        for L,R,i,j,quartet in records:
            for n,p in enumerate(quartet):
                if any(audit.shared_root(p, q, max(lo, a), min(hi, b)) for q,a,b in group if max(lo,a)<=min(hi,b)):
                    sl,sr=sign_at(p,xl),sign_at(p,xr)
                    if sl*sr<0:
                        counts["sign_change"]+=1; by_pair[(L,R)]["sign_change"]+=1; typ="sign_change"
                    else:
                        counts["touch_no_sign_change"]+=1; by_pair[(L,R)]["touch_no_sign_change"]+=1; typ="touch_no_sign_change"
                    active.append((L+R,i,j,n,typ,sl,sr))
        if lo==0 or hi==1: counts["boundary_root"]+=1
        detail.append((k,len(active),sum(1 for a in active if a[4]=="sign_change")))
    print("AH.7.887 orientation-event classification: PASS")
    print("Distinct event times:",len(roots))
    print("Orientation-polynomial incidences:",sum(x[1] for x in detail))
    print("Sign-changing incidences:",counts["sign_change"])
    print("Non-sign-changing zero incidences:",counts["touch_no_sign_change"])
    print("Boundary-root groups:",counts["boundary_root"])
    print("By strand pair:",by_pair)
    print("Per-time (index, incidences, sign changes):",detail)
    print("Classification is algebraic orientation-sign behavior only; it does")
    print("not by itself classify geometric crossing birth/death or over/under.")
if __name__=="__main__": main()
