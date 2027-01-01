#!/usr/bin/env python3
"""AH.7.857: exact unique crossing census on every global open time cell."""
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
GROUP=ROOT/"verificadores"/"tn_v_008_global_event_point_grouping.py"
spec=importlib.util.spec_from_file_location("grouping",GROUP)
grouping=importlib.util.module_from_spec(spec); spec.loader.exec_module(grouping)
inc=grouping.inc; audit=grouping.audit; inv=grouping.inv; T=inc.T
PAIRS=grouping.PAIRS


def cross_point(a,b,c,d):
    r=(b[0]-a[0],b[1]-a[1]); s=(d[0]-c[0],d[1]-c[1])
    den=r[0]*s[1]-r[1]*s[0]
    if den==0: return None
    z=(c[0]-a[0],c[1]-a[1])
    u=sp.Rational(z[0]*s[1]-z[1]*s[0],den)
    v=sp.Rational(z[0]*r[1]-z[1]*r[0],den)
    if 0<=u<=1 and 0<=v<=1:
        return (sp.cancel(a[0]+u*r[0]),sp.cancel(a[1]+u*r[1]))
    return None


def census(paths,left,right):
    pts=set(); records=0
    for a,b in zip(paths[left],paths[left][1:]):
        for c,d in zip(paths[right],paths[right][1:]):
            p=cross_point(a,b,c,d)
            if p is not None:
                pts.add(p); records+=1
    return len(pts),records


def main():
    states=inv.states_on_common_disk()
    entries=[]; polys=[]
    for left,right in PAIRS:
        p0,p1=states["before"][left],states["after"][left]
        q0,q1=states["before"][right],states["after"][right]
        for i in range(len(p0)-1):
            for j in range(len(q0)-1):
                entries.append((left,right,
                    (inc.moving(p0[i],p1[i]),inc.moving(p0[i+1],p1[i+1])),
                    (inc.moving(q0[j],q1[j]),inc.moving(q0[j+1],q1[j+1]))))
                polys.extend((
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j],q1[j]),
                    inv.orient_poly(p0[i],p1[i],p0[i+1],p1[i+1],q0[j+1],q1[j+1]),
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i],p1[i]),
                    inv.orient_poly(q0[j],q1[j],q0[j+1],q1[j+1],p0[i+1],p1[i+1])))
    roots,_=audit.root_groups(polys)
    bounds=[sp.Rational(0)]+[(lo+hi)/2 for lo,hi,_ in roots]+[sp.Rational(1)]
    counts={pair:[] for pair in PAIRS}; multiplicities={pair:[] for pair in PAIRS}
    for k,(a,b) in enumerate(zip(bounds,bounds[1:])):
        t=(a+b)/2
        paths={name:tuple(tuple(sp.cancel(x.subs(T,t)) for x in P)
                          for P in (states["before"][name],)) for name in ()}
        paths={}
        for name in ("A","B","C"):
            p0,p1=states["before"][name],states["after"][name]
            paths[name]=tuple(tuple(sp.cancel(sp.Rational(x)+(sp.Rational(y)-sp.Rational(x))*t)
                                    for x,y in zip(v0,v1))
                              for v0,v1 in zip(p0,p1))
        for pair in PAIRS:
            n,m=census(paths,*pair)
            counts[pair].append(n); multiplicities[pair].append(m)
            assert n==1,("unique crossing count changed",k,t,pair,n,m)
    print("AH.7.857 exact global open-cell crossing census: PASS")
    print("Distinct global event times:",len(roots))
    print("Complementary open cells checked:",len(bounds)-1)
    for pair in PAIRS:
        print("Pair",pair,"unique geometric crossing counts:",sorted(set(counts[pair])))
        print("Pair",pair,"segment incidence multiplicities:",sorted(set(multiplicities[pair])))
    print("Every rational sample in every complementary cell has exactly")
    print("one unique geometric crossing point for each strand pair.")
    print("This does not classify all algebraic event instants, over/under")
    print("height preservation, or ambient isotopy.")


if __name__=="__main__":
    main()
