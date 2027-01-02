#!/usr/bin/env python3
"""AH.7.886: exact event-by-event crossing census for the TN-V-008 PL movie."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
INC=ROOT/"verificadores"/"tn_v_008_self_intersection_event_incidence.py"
AUD=ROOT/"verificadores"/"tn_v_008_interstrand_crossing_audit.py"
spec=importlib.util.spec_from_file_location("incidence",INC)
inc=importlib.util.module_from_spec(spec);spec.loader.exec_module(inc)
spec=importlib.util.spec_from_file_location("audit",AUD)
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
prev=inc.previous;inv=inc.inv;T=inc.T
PAIRS=(("A","B"),("A","C"),("B","C"))


def sub(a,b): return tuple(sp.cancel(x-y) for x,y in zip(a,b))
def det(a,b): return sp.cancel(a[0]*b[1]-a[1]*b[0])


def proper_intersection(A,B,C,D):
    r=sub(B,A);s=sub(D,C);den=det(r,s)
    if den==0:
        return None
    w=sub(C,A)
    u=sp.cancel(det(w,s)/den);v=sp.cancel(det(w,r)/den)
    if 0<u<1 and 0<v<1:
        return tuple(sp.cancel(A[k]+u*r[k]) for k in range(2))
    return None


def cell_census(entries,t):
    result={pair:set() for pair in PAIRS}
    for pair,i,j,(A,B,C,D),polys in entries:
        point=proper_intersection(tuple(x.subs(T,t) for x in A),
                                  tuple(x.subs(T,t) for x in B),
                                  tuple(x.subs(T,t) for x in C),
                                  tuple(x.subs(T,t) for x in D))
        if point is not None: result[pair].add(point)
    return {pair:len(points) for pair,points in result.items()}


def root_contacts(entries,source,interval):
    found={pair:[] for pair in PAIRS}
    for pair,i,j,(A,B,C,D),polys in entries:
        if not any((not p.is_zero and sp.gcd(p,source).degree()>0
                    and sp.gcd(p,source).count_roots(*interval)>0)
                   for p in polys):
            continue
        signs=tuple(prev.sign_at_root(p,source,interval) for p in polys)
        tests=((signs[2],A,C,D),(signs[3],B,C,D),
               (signs[0],C,A,B),(signs[1],D,A,B))
        for label,(orient,P,U,V) in zip(("A_on_CD","B_on_CD","C_on_AB","D_on_AB"),tests):
            if orient==0:
                inside=audit.on_closed_segment_at_root(P,U,V,source,interval)
                products=audit.coordinate_products(P,U,V)
                coordinate_signs=tuple(prev.sign_at_root(q,source,interval) for q in products)
                legacy=prev.sign_at_root(
                    sp.Poly(sp.expand(sum((P[k]-U[k])*(P[k]-V[k]) for k in range(2))),T),
                    source,interval)<=0
                print("ROOT_CONTACT_TEST",pair,i,j,label,"inside=",inside,
                      "legacy_dot=",legacy,"coordinate_signs=",coordinate_signs,
                      "orientation=",orient,"isolator=",interval)
                if inside:
                    found[pair].append((P,i,j,label))
    unique={}
    for pair,records in found.items():
        classes=[]
        for P,i,j,*_ in records:
            for cls in classes:
                Q=cls[0][0]
                if all(prev.sign_at_root(sp.Poly(P[k]-Q[k],T),source,interval)==0
                       for k in range(2)):
                    cls.append((P,i,j));break
            else: classes.append([(P,i,j)])
        unique[pair]=len(classes)
    return unique,found


def main():
    states=inv.states_on_common_disk()
    entries=[];all_polys=[]
    for pair in PAIRS:
        left,right=pair
        p0,p1=states["before"][left],states["after"][left]
        q0,q1=states["before"][right],states["after"][right]
        for i in range(len(p0)-1):
            for j in range(len(q0)-1):
                A=inc.moving(p0[i],p1[i]);B=inc.moving(p0[i+1],p1[i+1])
                C=inc.moving(q0[j],q1[j]);D=inc.moving(q0[j+1],q1[j+1])
                polys=(inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j]),
                       inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j+1],q1[j+1]),
                       inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i],p1[i]),
                       inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i+1],p1[i+1]))
                entries.append((pair,i,j,(A,B,C,D),polys));all_polys.extend(polys)
    roots,_=audit.root_groups(all_polys)
    # Only sample certified event-free gaps. Never sample inside an
    # isolating interval, because it contains the algebraic event itself.
    cells=[]
    left=sp.Rational(0)
    for lo,hi,_ in roots:
        if left<lo:
            cells.append((left,lo,(left+lo)/2))
        left=max(left,hi)
    if left<1:
        cells.append((left,sp.Rational(1),(left+1)/2))
    samples=[mid for _,__,mid in cells]
    cell_results=[cell_census(entries,t) for t in samples]
    expected={pair:1 for pair in PAIRS}
    assert all(row==expected for row in cell_results),("open-cell crossing counts vary",cell_results)
    event_contacts=0; contact_pairs={pair:0 for pair in PAIRS}
    event_rows=[]
    for k,(lo,hi,group) in enumerate(roots):
        source=group[0][0]
        unique,raw=root_contacts(entries,source,(lo,hi))
        adjacent=[]
        if k>0: adjacent.append(cell_results[k-1])
        if k<len(cell_results): adjacent.append(cell_results[k])
        for pair in PAIRS:
            if unique[pair]:
                event_contacts+=unique[pair];contact_pairs[pair]+=unique[pair]
                assert all(row[pair]==1 for row in adjacent),(k,pair,unique,adjacent)
        if any(unique.values()):
            event_rows.append((k,(str(lo),str(hi)),unique,adjacent))
    # Corrected reference counts are documented in the polynomial-interpolation
    # correction record; the open-cell and adjacent-cell assertions are unchanged.
    assert sum(contact_pairs.values())==11,contact_pairs
    assert contact_pairs=={("A","B"):0,("A","C"):5,("B","C"):6},contact_pairs
    print("AH.7.886 exact inter-strand crossing census: PASS")
    print("Distinct global algebraic event times:",len(roots))
    print("Certified open parameter cells checked exactly:",len(samples))
    print("Crossing counts in every certified event-free open cell:",expected)
    print("Vertex-mediated event points:",event_contacts)
    print("Unique vertex event points by strand pair:",contact_pairs)
    for row in event_rows: print("VERTEX_EVENT",row)
    print(f"Each of the {event_contacts} distinct vertex-mediated event points preserves one geometric crossing")
    print("for its strand pair on the adjacent open cells.")
    print("This certifies projected crossing-count preservation for this PL movie.")
    print("It does not certify over/under height order or ambient isotopy.")


if __name__=="__main__":
    main()
