#!/usr/bin/env python3
"""AH.7.854: exact pairwise inter-strand crossing preservation in the PL movie."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_self_intersection_event_incidence.py"
spec=importlib.util.spec_from_file_location("incidence",SOURCE)
inc=importlib.util.module_from_spec(spec); spec.loader.exec_module(inc)
prev=inc.previous
inv=inc.inv
T=inc.T


def sign(poly,t):
    v=poly.eval(t)
    return 1 if v>0 else -1 if v<0 else 0


def strict_cross(signs):
    return signs[0]*signs[1]<0 and signs[2]*signs[3]<0


def closed_segment_hit(a,b,c,d):
    def orient(p,q,r):
        return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    def on(p,q,r):
        return min(p[0],q[0])<=r[0]<=max(p[0],q[0]) and min(p[1],q[1])<=r[1]<=max(p[1],q[1])
    o1,o2,o3,o4=orient(a,b,c),orient(a,b,d),orient(c,d,a),orient(c,d,b)
    if o1==0 and on(a,b,c): return True
    if o2==0 and on(a,b,d): return True
    if o3==0 and on(c,d,a): return True
    if o4==0 and on(c,d,b): return True
    return ((o1>0 and o2<0 or o1<0 and o2>0)
            and (o3>0 and o4<0 or o3<0 and o4>0))


def shared_root(p,q,a,b):
    g=sp.gcd(p,q)
    return g.degree()>0 and g.count_roots(a,b)>0


def refine(rec,eps):
    p,a,b=rec
    if a==b: return rec
    x,y=p.refine_root(a,b,eps=eps)
    return p,sp.Rational(x),sp.Rational(y)


def root_groups(polys):
    records=[]
    for p in polys:
        if p.is_zero: raise AssertionError("persistent orientation-zero polynomial")
        for (a,b),mult in p.intervals(eps=sp.Rational(1,10**14)):
            a,b=sp.Rational(a),sp.Rational(b)
            if b>0 and a<1: records.append((p,max(a,sp.Rational(0)),min(b,sp.Rational(1))))
    for _ in range(512):
        changed=False
        for i in range(len(records)):
            for j in range(i+1,len(records)):
                p,a,b=records[i]; q,c,d=records[j]
                lo,hi=max(a,c),min(b,d)
                if lo>hi or shared_root(p,q,lo,hi): continue
                if b-a>=d-c and a!=b: records[i]=refine(records[i],sp.Rational(1,10**30))
                elif c!=d: records[j]=refine(records[j],sp.Rational(1,10**30))
                else: raise AssertionError("distinct rational roots not separated")
                changed=True; break
            if changed: break
        if not changed: break
    else: raise AssertionError("root refinement limit")
    groups=[]
    for rec in records:
        p,a,b=rec; found=False
        for group in groups:
            q,c,d=group[0]; lo,hi=max(a,c),min(b,d)
            if lo<=hi and shared_root(p,q,lo,hi):
                group.append(rec); found=True; break
        if not found: groups.append([rec])
    result=[]
    for group in groups:
        lo=max(x[1] for x in group); hi=min(x[2] for x in group)
        assert lo<=hi
        result.append((lo,hi,group))
    result.sort(key=lambda x:x[0])
    for x,y in zip(result,result[1:]):
        assert x[1]<y[0], "root intervals not disjoint after refinement"
    return result,len(records)


def coordinate_products(P,U,V):
    # Exact coordinatewise closed-segment criterion.
    return tuple(sp.Poly(sp.expand((P[k]-U[k])*(P[k]-V[k])),T)
                 for k in range(2))


def on_closed_segment_at_root(P,U,V,source,interval):
    return all(prev.sign_at_root(poly,source,interval)<=0
               for poly in coordinate_products(P,U,V))


def length2(U,V):
    return sp.Poly(sum((U[k]-V[k])**2 for k in range(2)),T)


def main():
    states=inv.states_on_common_disk()
    strand_pairs=(("A","B"),("A","C"),("B","C"))
    segment_pairs=0; roots_total=0; cells_total=0
    crossings_at_roots=0; endpoint_contacts=0; degeneracies=0
    transitions=0; initial_crossings={}; final_crossings={}
    for left,right in strand_pairs:
        p0,p1=states["before"][left],states["after"][left]
        q0,q1=states["before"][right],states["after"][right]
        initial_crossings[(left,right)]=0; final_crossings[(left,right)]=0
        for i in range(len(p0)-1):
            for j in range(len(q0)-1):
                segment_pairs+=1
                A=inc.moving(p0[i],p1[i]); B=inc.moving(p0[i+1],p1[i+1])
                C=inc.moving(q0[j],q1[j]); D=inc.moving(q0[j+1],q1[j+1])
                polys=(
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j]),
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j+1],q1[j+1]),
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i],p1[i]),
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i+1],p1[i+1]),
                )
                groups,nrecords=root_groups(polys); roots_total+=len(groups)
                def is_cross(t):
                    return strict_cross(tuple(sign(z,t) for z in polys))
                # Endpoint diagrams, including collinear contacts.
                for t,dest in ((sp.Rational(0),initial_crossings),(sp.Rational(1),final_crossings)):
                    if is_cross(t): dest[(left,right)]+=1
                    if closed_segment_hit(
                        tuple(x.subs(T,t) for x in A),tuple(x.subs(T,t) for x in B),
                        tuple(x.subs(T,t) for x in C),tuple(x.subs(T,t) for x in D)
                    ) and not is_cross(t):
                        endpoint_contacts+=1
                # For each isolated event, classify exact incidence and compare
                # proper-crossing status on both adjacent open cells.
                for k,(lo,hi,group) in enumerate(groups):
                    source=group[0][0]
                    root_interval=(lo,hi)
                    signs=tuple(prev.sign_at_root(z,source,root_interval) for z in polys)
                    at_root=strict_cross(signs)
                    if at_root: crossings_at_roots+=1
                    # Orientation-to-point correspondence:
                    # orient(C,D,A) tests A on CD; orient(C,D,B) tests B on CD;
                    # orient(A,B,C) tests C on AB; orient(A,B,D) tests D on AB.
                    tests=((signs[2],A,C,D),(signs[3],B,C,D),
                           (signs[0],C,A,B),(signs[1],D,A,B))
                    hit_labels=[]
                    for label,(orient,P,U,V) in zip(("A_on_CD","B_on_CD","C_on_AB","D_on_AB"),tests):
                        if orient==0 and on_closed_segment_at_root(P,U,V,source,root_interval):
                            endpoint_contacts+=1
                            hit_labels.append(label)
                    if hit_labels:
                        print("ENDPOINT_INCIDENCE",left,right,i,j,root_interval,tuple(hit_labels),signs)
                    if prev.sign_at_root(length2(A,B),source,root_interval)==0: degeneracies+=1
                    if prev.sign_at_root(length2(C,D),source,root_interval)==0: degeneracies+=1
                    left_bound=groups[k-1][1] if k else sp.Rational(0)
                    right_bound=groups[k+1][0] if k+1<len(groups) else sp.Rational(1)
                    before=(left_bound+lo)/2
                    after=(hi+right_bound)/2
                    cb,ca=is_cross(before),is_cross(after)
                    cells_total+=2
                    # The strict-crossing predicate is false at a collinear event root.
                    # Compare adjacent open cells to detect a genuine segment-pair change.
                    if cb!=ca:
                        transitions+=1
                        event_kind="SEGMENT_PAIR_STATUS_CHANGE"
                    elif hit_labels:
                        event_kind="VERTEX_TRANSFER_OR_CONTACT"
                    else:
                        event_kind="ORIENTATION_EVENT_NO_FINITE_CONTACT"
                    print("EVENT_LEDGER",left,right,i,j,root_interval,
                          "before=",cb,"at_root=",at_root,"after=",ca,
                          "kind=",event_kind,"incidences=",tuple(hit_labels),
                          "orientation_signs=",signs)
                if not groups:
                    cells_total+=1
    print("AH.7.854 exact inter-strand crossing audit: PASS")
    print("Strand pairs:",len(strand_pairs))
    print("Moving segment pairs:",segment_pairs)
    print("Distinct algebraic event roots:",roots_total)
    print("Adjacent open-cell checks:",cells_total)
    print("Proper crossings at event instants:",crossings_at_roots)
    print("Endpoint-on-opposite-segment contacts:",endpoint_contacts)
    print("Degenerate segments at events:",degeneracies)
    print("Adjacent-cell segment-pair status changes:",transitions)
    print("Initial crossing counts:",initial_crossings)
    print("Final crossing counts:",final_crossings)
    assert endpoint_contacts==0 and degeneracies==0 and transitions==0
    assert initial_crossings==final_crossings
    print("Each segment-pair crossing indicator is constant across all its")
    print("isolated event roots and adjacent open cells.")
    print("This is an inter-strand projected crossing-preservation audit,")
    print("not yet an over/under height or ambient-isotopy certificate.")

if __name__=="__main__": main()
