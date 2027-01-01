#!/usr/bin/env python3
"""AH.7.853: disjoint algebraic-root separation and complete open-cell coverage."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_self_intersection_event_incidence.py"
spec=importlib.util.spec_from_file_location("incidence",SOURCE)
inc=importlib.util.module_from_spec(spec); spec.loader.exec_module(inc)
inv=inc.inv
T=inc.T


def sign_at_rational(poly,t):
    v=poly.eval(t)
    return 1 if v>0 else -1 if v<0 else 0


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


def shared_root(p, q, a, b):
    if a>b: return False
    g=sp.gcd(p,q)
    return g.degree()>0 and g.count_roots(a,b)>0


def refine_record(record, eps):
    p,lo,hi=record
    if lo==hi: return record
    a,b=p.refine_root(lo,hi,eps=eps)
    return (p,sp.Rational(a),sp.Rational(b))


def separate_and_group(records):
    records=list(records)
    # Each record isolates one root of its source polynomial. Refine distinct
    # roots until their rational isolating intervals are disjoint. If two
    # polynomials share the root, their gcd certifies that equality.
    for _ in range(512):
        changed=False
        for i in range(len(records)):
            for j in range(i+1,len(records)):
                p,a,b=records[i]; q,c,d=records[j]
                left,right=max(a,c),min(b,d)
                if left>right: continue
                if shared_root(p,q,left,right):
                    continue
                # Distinct roots with overlapping/touching intervals.
                width_i=b-a; width_j=d-c
                if width_i>=width_j and a!=b:
                    records[i]=refine_record(records[i],sp.Rational(1,10**30))
                elif c!=d:
                    records[j]=refine_record(records[j],sp.Rational(1,10**30))
                else:
                    raise AssertionError(("unseparated rational root",records[i],records[j]))
                changed=True
                break
            if changed: break
        if not changed: break
    else:
        raise AssertionError("root separation exceeded refinement limit")
    # Build equivalence classes by certified common roots.
    groups=[]
    for rec in records:
        p,a,b=rec
        placed=False
        for group in groups:
            q,c,d=group[0]
            lo,hi=max(a,c),min(b,d)
            if lo<=hi and shared_root(p,q,lo,hi):
                group.append(rec); placed=True; break
        if not placed: groups.append([rec])
    # Refine distinct group intervals to strict separation, then use their hull.
    result=[]
    for group in groups:
        lo=min(x[1] for x in group); hi=max(x[2] for x in group)
        result.append((lo,hi,group))
    result.sort(key=lambda x:x[0])
    for x,y in zip(result,result[1:]):
        assert x[1]<y[0], ("root intervals not strictly separated",x[:2],y[:2])
    return result


def main():
    states=inv.states_on_common_disk()
    pairs=0; root_records=0; distinct_roots=0; cells=0
    proper_cells=0; persistent=0; endpoint_hits=0; zero_sign_cells=0
    for name in inv.transport.LABELS:
        p0,p1=states["before"][name],states["after"][name]
        for i in range(len(p0)-1):
            for j in range(i+2,len(p0)-1):
                pairs+=1
                A0,A1=p0[i],p1[i]; B0,B1=p0[i+1],p1[i+1]
                C0,C1=p0[j],p1[j]; D0,D1=p0[j+1],p1[j+1]
                polys=(
                    inv.orient_poly(A0,A1,B0,B1,C0,C1),
                    inv.orient_poly(A0,A1,B0,B1,D0,D1),
                    inv.orient_poly(C0,C1,D0,D1,A0,A1),
                    inv.orient_poly(C0,C1,D0,D1,B0,B1),
                )
                if any(q.is_zero for q in polys):
                    persistent+=1
                    continue
                records=[]
                for poly in polys:
                    for (lo,hi),mult in poly.intervals(eps=sp.Rational(1,10**12)):
                        lo,hi=sp.Rational(lo),sp.Rational(hi)
                        if hi>0 and lo<1:
                            records.append((poly,max(lo,sp.Rational(0)),min(hi,sp.Rational(1))))
                root_records+=len(records)
                roots=separate_and_group(records)
                distinct_roots+=len(roots)
                cuts=[sp.Rational(0)]
                for lo,hi,group in roots:
                    if lo>cuts[-1]:
                        t=(cuts[-1]+lo)/2
                        signs=tuple(sign_at_rational(q,t) for q in polys)
                        if any(s==0 for s in signs): zero_sign_cells+=1
                        cells+=1
                        if signs[0]*signs[1]<0 and signs[2]*signs[3]<0:
                            proper_cells+=1
                    cuts.append(max(cuts[-1],hi))
                if cuts[-1]<1:
                    t=(cuts[-1]+1)/2
                    signs=tuple(sign_at_rational(q,t) for q in polys)
                    if any(s==0 for s in signs): zero_sign_cells+=1
                    cells+=1
                    if signs[0]*signs[1]<0 and signs[2]*signs[3]<0:
                        proper_cells+=1
                # Exact endpoint checks for each pair, including collinear cases.
                for t in (sp.Rational(0),sp.Rational(1)):
                    pts=[]
                    for P,Q in ((A0,A1),(B0,B1),(C0,C1),(D0,D1)):
                        pts.append(tuple(P[k]+t*(Q[k]-P[k]) for k in range(2)))
                    if closed_segment_hit(*pts): endpoint_hits+=1
    print("AH.7.853 root separation and open-cell coverage: PASS")
    print("Nonadjacent same-strand segment pairs:",pairs)
    print("Root records before algebraic deduplication:",root_records)
    print("Distinct algebraic roots after gcd reconciliation:",distinct_roots)
    print("Strictly separated root isolating intervals: certified")
    print("Open temporal cells sampled:",cells)
    print("Cells with zero orientation at rational sample:",zero_sign_cells)
    print("Cells with proper crossing:",proper_cells)
    print("Pairs with persistent zero orientation:",persistent)
    print("Endpoint diagram intersections:",endpoint_hits)
    assert persistent==0 and zero_sign_cells==0 and proper_cells==0 and endpoint_hits==0
    print("Every complementary open cell is covered by a rational sample")
    print("between strictly separated, gcd-reconciled algebraic root intervals.")
    print("This strengthens the finite self-intersection audit; ambient isotopy")
    print("and completeness of the full multi-strand event model remain separate.")

if __name__=="__main__": main()
