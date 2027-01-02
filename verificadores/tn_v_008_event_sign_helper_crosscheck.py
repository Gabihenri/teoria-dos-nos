#!/usr/bin/env python3
"""AH.7.891: compare exact sign helpers and finite-segment predicates at shared roots."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/"verificadores"/path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
inc=load("inc856","tn_v_008_self_intersection_event_incidence.py")
audit=load("audit856","tn_v_008_interstrand_crossing_audit.py")
ah=load("ah841","tn_v_008_event_classification.py")
finite=load("finite841","tn_v_008_finite_segment_incidence.py")
T=inc.T

def main():
    states=inc.inv.states_on_common_disk()
    entries=[];all_polys=[]
    for left,right in (("A","B"),("A","C"),("B","C")):
        p0,p1=states["before"][left],states["after"][left]
        q0,q1=states["before"][right],states["after"][right]
        for i in range(len(p0)-1):
            for j in range(len(q0)-1):
                raw=(p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j],q0[j+1],q1[j+1])
                polys=(
                    inc.inv.orient_poly(raw[0],raw[1],raw[2],raw[3],raw[4],raw[5]),
                    inc.inv.orient_poly(raw[0],raw[1],raw[2],raw[3],raw[6],raw[7]),
                    inc.inv.orient_poly(raw[4],raw[5],raw[6],raw[7],raw[0],raw[1]),
                    inc.inv.orient_poly(raw[4],raw[5],raw[6],raw[7],raw[2],raw[3]))
                entries.append((left,right,i,j,raw,polys));all_polys.extend(polys)
    roots,_=audit.root_groups(all_polys)
    root_count=pair_root_count=orientation_sign_disagreements=product_sign_disagreements=0
    hits_prev=hits_ah=0;hit_rows=[]
    for lo,hi,group in roots:
        source=group[0][0];iv=(lo,hi);root_count+=1
        for left,right,i,j,raw,polys in entries:
            if not any((sp.gcd(p,source).degree()>0 and sp.gcd(p,source).count_roots(lo,hi)>0) for p in polys):
                continue
            pair_root_count+=1
            signs_prev=tuple(inc.previous.sign_at_root(p,source,iv) for p in polys)
            signs_ah=tuple(ah.sign_at_root(source,iv,p) for p in polys)
            if signs_prev!=signs_ah:
                orientation_sign_disagreements+=1
            A=inc.moving(raw[0],raw[1]);B=inc.moving(raw[2],raw[3])
            C=inc.moving(raw[4],raw[5]);D=inc.moving(raw[6],raw[7])
            tests=((signs_prev[2],A,raw[0],raw[1],(raw[4],raw[6]),(raw[5],raw[7]),"A-on-CD"),
                   (signs_prev[3],B,raw[2],raw[3],(raw[4],raw[6]),(raw[5],raw[7]),"B-on-CD"),
                   (signs_prev[0],C,raw[4],raw[5],(raw[0],raw[2]),(raw[1],raw[3]),"C-on-AB"),
                   (signs_prev[1],D,raw[6],raw[7],(raw[0],raw[2]),(raw[1],raw[3]),"D-on-AB"))
            for orient,P,p0,p1,s0,s1,label in tests:
                if orient!=0: continue
                U=inc.moving(s0[0],s1[0]);V=inc.moving(s0[1],s1[1])
                products=[sp.Poly(sp.expand((P[k]-U[k])*(P[k]-V[k])),T) for k in (0,1)]
                signs_a=tuple(inc.previous.sign_at_root(x,source,iv) for x in products)
                signs_b=tuple(ah.sign_at_root(source,iv,x) for x in products)
                if signs_a!=signs_b: product_sign_disagreements+=1
                pred_a=all(x<=0 for x in signs_a);pred_b=all(x<=0 for x in signs_b)
                if pred_a:hits_prev+=1
                if pred_b:hits_ah+=1
                if pred_a or pred_b:
                    hit_rows.append((left+right,i,j,label,iv,signs_a,signs_b))
    print("AH.7.891 shared-root sign-helper cross-check: PASS")
    print("Distinct global root groups:",root_count)
    print("Segment-pair/root combinations examined:",pair_root_count)
    print("Orientation-sign helper disagreements:",orientation_sign_disagreements)
    print("Coordinate-product sign helper disagreements:",product_sign_disagreements)
    print("Finite endpoint predicates accepted by AH.856 helper:",hits_prev)
    print("Finite endpoint predicates accepted by AH.841 helper:",hits_ah)
    print("Representative accepted records:")
    for row in hit_rows: print(row)
    print("This compares both sign helpers on the same roots and same coordinate polynomials.")
    print("It does not prove event-list exhaustivity, global crossing constancy, or ambient isotopy.")
    assert orientation_sign_disagreements==0
    assert product_sign_disagreements==0
    assert hits_prev==hits_ah
if __name__=="__main__": main()
